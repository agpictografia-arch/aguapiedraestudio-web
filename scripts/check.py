"""Check del sitio: sale con 0 si pasa y con 1 si no pasa.

  python scripts/check.py          archivos del repo, sin red
  python scripts/check.py --prod   además, producción (páginas 200, internos 404)

Solo librería estándar. Las reglas vienen de CLAUDE.md; si cambia una, cambia aquí.
"""
import html
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aguapiedraestudio.app"
ESTUDIO = {"/", "/es/", "/companies/", "/empresas/"}
SIN_ANALYTICS = {"/marelle/privacy/", "/marelle/support/", "/mend/privacy/", "/mend/terms/",
                 "/mend/en/privacy/", "/mend/en/terms/"}
INTERNOS = ["CLAUDE.md", "STATUS.md", "docs/", ".claude/", "scripts/"]
SONDAS = ["/CLAUDE.md", "/STATUS.md", "/docs/briefs/empresas.md", "/.claude/launch.json", "/scripts/check.py"]
fallas, avisos = [], []


def falla(donde, que):
    fallas.append(f"{donde}: {que}")


class Pagina(HTMLParser):
    def __init__(self, texto):
        super().__init__()
        self.refs, self.ids, self.clases, self.alternas, self.jsonld = [], set(), set(), {}, []
        self.lang = self.canonical = self.descripcion = None
        self.titulo, self._en = "", None
        self.feed(texto)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.ids.add(a.get("id"))
        self.clases.update((a.get("class") or "").split())
        self._en = "titulo" if tag == "title" else "jsonld" if a.get("type") == "application/ld+json" else None
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta" and a.get("name") == "description":
            self.descripcion = a.get("content")
        if tag == "meta" and a.get("property") == "og:image":
            self.refs.append(a.get("content"))
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "link" and a.get("hreflang"):
            self.alternas[a["hreflang"]] = a.get("href")
        self.refs += [a[k] for k in ("href", "src", "poster") if a.get(k)]
        self.refs += [p.split()[0] for p in (a.get("srcset") or "").split(",") if p.strip()]

    def handle_data(self, data):
        if self._en == "titulo":
            self.titulo += data
        elif self._en == "jsonld":
            self.jsonld.append(data)

    def handle_endtag(self, tag):
        self._en = None


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout.split("\0")


archivos = {f for f in git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
            if f and (ROOT / f).is_file()}
paginas = {}
for f in sorted(archivos):
    if f.endswith("index.html") and not f.startswith(tuple(INTERNOS)):
        paginas["/" + f[: -len("index.html")]] = Pagina((ROOT / f).read_text(encoding="utf-8"))

tokens = {}
for url, p in paginas.items():
    for campo in ("lang", "titulo", "descripcion"):
        if not getattr(p, campo):
            falla(url, f"falta {campo}")
    if not p.canonical:
        avisos.append(f"{url}: sin canonical")
    elif p.canonical != SITE + url:
        falla(url, f"canonical apunta a {p.canonical}")
    for ref in p.refs:
        destino = urlparse(urljoin(SITE + url, ref))
        token = re.search(r"[?&]ct=([\w-]+)", ref)
        if token:
            tokens.setdefault(token[1], set()).add(url)
        elif destino.netloc == "apps.apple.com":
            falla(url, f"enlace al App Store sin token: {ref}")
        if destino.scheme not in ("http", "https") or destino.netloc != urlparse(SITE).netloc:
            continue
        ruta = unquote(destino.path) or "/"
        if ruta.startswith("/_vercel/"):
            continue
        if ruta not in paginas and ruta.lstrip("/") not in archivos:
            falla(url, f"enlace roto: {ref}")
        elif destino.fragment and ruta in paginas and destino.fragment not in paginas[ruta].ids:
            falla(url, f"ancla inexistente: {ref}")
    for idioma, href in p.alternas.items():
        otra = paginas.get((href or "").removeprefix(SITE))
        if otra is None or SITE + url not in otra.alternas.values():
            falla(url, f"hreflang {idioma} sin regreso: {href}")
    for bloque in p.jsonld:
        try:
            json.loads(bloque)
        except ValueError as e:
            falla(url, f"JSON-LD inválido: {e}")
    tiene = any("/_vercel/insights/script.js" in r for r in p.refs)
    if url in SIN_ANALYTICS and tiene:
        falla(url, "página legal con Analytics")
    if (url in ESTUDIO or url.startswith("/picot/") or url in ("/marelle/", "/marelle/es/")) and not tiene:
        falla(url, "falta Analytics")
    if url in ESTUDIO:
        for clase in sorted({"eyebrow", "num"} & p.clases):
            falla(url, f"Rams v2: clase .{clase}")
        texto = html.unescape((ROOT / url.lstrip("/") / "index.html").read_text(encoding="utf-8"))
        for estilo in ("uppercase", "letter-spacing"):
            if estilo in texto:
                falla(url, f"Rams v2: {estilo} en la página")
        for simbolo, nombre in (("→", "flecha"), ("·", "punto medio"), ("—", "guion largo")):
            if simbolo in texto:
                falla(url, f"Rams v2: {nombre} en el texto")

for url in sorted((ESTUDIO | SIN_ANALYTICS) - paginas.keys()):
    falla(url, "página esperada que no existe")
for token, urls in tokens.items():
    if len(urls) > 1:
        falla("App Store", f"token {token} repetido en {', '.join(sorted(urls))}")
if "uppercase" in (ROOT / "estudio.css").read_text(encoding="utf-8"):
    falla("estudio.css", "Rams v2: etiqueta en mayúsculas")

mapa = {e.text.strip().removeprefix(SITE) for e in ET.parse(ROOT / "sitemap.xml").iter()
        if e.tag.endswith("}loc")}
for url in sorted(paginas.keys() ^ mapa):
    falla("sitemap.xml", f"{'falta' if url in paginas else 'sobra'} {url}")
ignorados = (ROOT / ".vercelignore").read_text(encoding="utf-8").split()
for interno in INTERNOS:
    if interno not in ignorados:
        falla(".vercelignore", f"no excluye {interno}")

if "--prod" in sys.argv:
    def estado(ruta):
        try:
            with urllib.request.urlopen(SITE + ruta, timeout=20) as r:
                return ruta, r.status
        except urllib.error.HTTPError as e:
            return ruta, e.code
        except OSError as e:
            return ruta, str(e)

    with ThreadPoolExecutor(6) as grupo:
        for ruta, codigo in grupo.map(estado, [*paginas, *SONDAS]):
            esperado = 404 if ruta in SONDAS else 200
            if codigo != esperado:
                falla("producción", f"{ruta} responde {codigo}, se esperaba {esperado}")

for a in avisos:
    print("AVISO", a)
for f in fallas:
    print("FALLA", f)
print(f"{'NO PASA' if fallas else 'PASA'}: {len(paginas)} páginas, {len(fallas)} fallas")
sys.exit(1 if fallas else 0)
