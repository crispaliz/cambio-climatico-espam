"""Lluvia DIARIA 1986-2005 de las corridas históricas CORDEX SAM-44, recortada al Ecuador, para el cuaderno RD3_03.
Primero intenta leer solo el recorte por OPeNDAP (pocos MB); si no se puede, baja el archivo, lo recorta y lo borra.
Se puede interrumpir y repetir: lo ya recortado queda en <carpeta_temporal>.
Uso: python bajar_cordex_diario.py <carpeta_temporal> <salida.npz>   Dependencias: numpy, netCDF4, cftime
"""
import json, pathlib, re, socket, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
import numpy as np
import netCDF4, cftime

A0, A1 = 1986, 2005
BUSCADORES = ["https://esg-dn1.nsc.liu.se/esg-search/search", "https://esgf-data.dkrz.de/esg-search/search"]
RCM = ("SMHI-RCA4", "MPI-CSC-REMO2009")
tmp, salida = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
tmp.mkdir(parents=True, exist_ok=True)
socket.setdefaulttimeout(300)
CANDADO = Lock()  # netCDF4/HDF5 no admite dos hilos a la vez (fallo de segmentación)


def catalogo():
    q = dict(project="CORDEX", domain="SAM-44", experiment="historical", time_frequency="day", variable="pr", type="File",
             latest="true", format="application/solr+json", limit=2000)
    for b in BUSCADORES:
        try:
            d = json.loads(urllib.request.urlopen(b + "?" + urllib.parse.urlencode(q), timeout=90).read())["response"]["docs"]
            print(b, len(d), sorted({x["data_node"] for x in d}), flush=True)
            if d: return d
        except Exception as err:
            print("AVISO", b, err, flush=True)
    sys.exit("Ningún buscador de ESGF respondió.")


def recortar(ruta, titulo):
    with CANDADO, netCDF4.Dataset(ruta) as ds:
        ds.set_auto_mask(True)
        la, lo = np.asarray(ds["lat"][:]), (np.asarray(ds["lon"][:]) + 180) % 360 - 180
        i, j = np.where((la > -6) & (la < 2.5) & (lo > -93) & (lo < -74))
        c = (slice(int(i.min()), int(i.max()) + 1), slice(int(j.min()), int(j.max()) + 1))
        t = ds["time"]; f = cftime.num2date(t[:], t.units, getattr(t, "calendar", "standard"))
        ymd = np.array([x.year * 10000 + x.month * 100 + x.day for x in f]); ok = np.where((ymd // 10000 >= A0) & (ymd // 10000 <= A1))[0]
        if not len(ok): return None
        v = ds["pr"]; assert v.units.replace(" ", "") in ("kgm-2s-1",), v.units
        partes = [np.ma.filled(v[int(a):int(min(a + 366, ok[-1] + 1)), c[0], c[1]], np.nan) for a in range(int(ok[0]), int(ok[-1]) + 1, 366)]
        d = np.concatenate(partes).astype("f8") * 86400
        assert d.shape[0] == len(ok), (d.shape, len(ok))
        return dict(pr=d.astype("f2"), ymd=ymd[ok].astype("i4"), lat=la[c].astype("f4"), lon=lo[c].astype("f4"), cal=str(getattr(t, "calendar", "standard")))


def procesar(par):
    titulo, d = par
    destino = tmp / (titulo[:-3] + ".npz")
    if destino.exists(): return f"ya {titulo}"
    dap = [u for u in d["OPENDAP"]]; http = [x for u in d["HTTPServer"] for x in (u.replace("http://", "https://"), u)]
    r, via, fallas = None, "", []
    for u in dict.fromkeys(dap):
        try: r, via = recortar(u.removesuffix(".html"), titulo), "OPeNDAP"; break
        except Exception as err: fallas.append(f"DAP {type(err).__name__} {str(err)[:90]}")
    if not via:
        for u in dict.fromkeys(http):
            nc = tmp / titulo
            try:
                with urllib.request.urlopen(u, timeout=300) as e, open(nc, "wb") as s:
                    while b := e.read(1 << 20): s.write(b)
                r, via = recortar(str(nc), titulo), "descarga"; break
            except Exception as err: fallas.append(f"HTTP {type(err).__name__} {str(err)[:90]}"); time.sleep(3)
            finally: nc.unlink(missing_ok=True)
    if not via: return f"FALTA {titulo} · " + " | ".join(fallas)
    if r is None: return f"sin años {titulo}"
    parcial = tmp / (titulo[:-3] + ".parcial.npz"); np.savez_compressed(parcial, **r); parcial.rename(destino)
    return f"ok {titulo} {via} {len(r['ymd'])} días" + (f" (tras {len(fallas)} fallas: {fallas[0]})" if fallas else "")


urls = {}
for d in catalogo():
    m = re.search(r"_(\d{4})\d{4}-(\d{4})\d{4}\.nc$", d["title"])
    if m and int(m[2]) >= A0 and int(m[1]) <= A1 and any(r in d["title"] for r in RCM):
        x = urls.setdefault(d["title"], {"OPENDAP": [], "HTTPServer": []})
        for u in d["url"]:
            for s in x:
                if u.endswith("|" + s): x[s].append(u.split("|")[0])
print(len(urls), "archivos", flush=True)
with ThreadPoolExecutor(2) as ex:
    for msg in ex.map(procesar, sorted(urls.items())): print(msg, flush=True)

corridas, out = {}, {}
for f in sorted(tmp.glob("pr_*.npz")):
    if ".parcial" in f.name: continue
    _, dom, gcm, exp, miembro, rcm, ver, *_ = f.stem.split("_")
    corridas.setdefault((gcm, miembro, rcm, ver), []).append(f)
for k, fs in corridas.items():
    z = [np.load(f) for f in fs]
    ymd, u = np.unique(np.concatenate([x["ymd"] for x in z]), return_index=True)
    pr = np.concatenate([x["pr"] for x in z])[u]
    por_anio = np.bincount(ymd // 10000 - A0, minlength=A1 - A0 + 1)
    if por_anio.min() < 330:
        print("INCOMPLETA", k, dict(enumerate(por_anio.tolist(), A0))); continue
    for n, a in dict(pr=pr, ymd=ymd, lat=z[0]["lat"], lon=z[0]["lon"]).items(): out["|".join((*k, n))] = a
    print("COMPLETA", k, z[0]["cal"], pr.shape, f"media {np.nanmean(pr.astype('f8')):.2f} mm/día, máximo {np.nanmax(pr):.0f}, vacíos {int(np.isnan(pr).sum())}", flush=True)
salida.parent.mkdir(parents=True, exist_ok=True)
np.savez_compressed(salida, **out)
print("CORRIDAS COMPLETAS:", len(out) // 4)
print("SALIDA", salida, salida.stat().st_size)
