const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for (const n of [1,2,3,4,5]){
 await p.goto(`file:///home/user/lecturas/out/lc${n}.html`,{waitUntil:'networkidle'});
 await p.pdf({path:`/home/user/lecturas/out/lc${n}.pdf`,format:'A4',printBackground:true,displayHeaderFooter:true,
  headerTemplate:'<span></span>',
  footerTemplate:`<div style="width:100%;font-family:DejaVu Sans,sans-serif;font-size:8px;color:#6b7580;text-align:center">CCA-LC-0${n} · <span class="pageNumber"></span></div>`,
  margin:{top:'20mm',bottom:'22mm',left:'20mm',right:'20mm'}});
}
await b.close();})();
