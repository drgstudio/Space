#!/usr/bin/env python3
"""Troca o endereço do site em index.html, robots.txt e sitemap.xml.
Uso: python3 definir_dominio.py https://meusite.com/Space   (sem barra no fim)"""
import sys, pathlib
ATUAL = "https://drgstudio.github.io/Space"
if len(sys.argv) != 2 or not sys.argv[1].startswith("http"):
    sys.exit("Uso: python3 definir_dominio.py https://meusite.com/Space")
base = sys.argv[1].rstrip("/")
n = 0
for f in ["index.html", "robots.txt", "sitemap.xml"]:
    p = pathlib.Path(f); t = p.read_text(encoding="utf-8")
    if ATUAL in t:
        p.write_text(t.replace(ATUAL, base), encoding="utf-8"); n += 1
print(f"Pronto: endereço definido como {base} em {n} ficheiro(s).")
