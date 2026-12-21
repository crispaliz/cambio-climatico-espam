set -e
cd /home/user/lecturas/src
for n in 1 2 3 4 5; do
  f=lc$n
  pandoc $f.md -f markdown -t html5 -s --css style.css --embed-resources --metadata title="Lectura complementaria $n" --metadata pagetitle="Lectura complementaria $n" -V title= -o ../out/$f.html 2>/dev/null || pandoc $f.md -f markdown -t html5 -s --css style.css --self-contained --metadata pagetitle="Lectura complementaria $n" -o ../out/$f.html
  pandoc $f.md -f markdown -t docx --reference-doc=/tmp/lg/lg4.docx -o ../out/$f.docx
done
