"""Coleta de atos públicos em HTML. Executar na raiz; não publica automaticamente."""
import datetime as dt
import hashlib
import html
import json
import re
import time
import unicodedata
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "fontes" / "legislacao"
CAT = DEST / "catalogo.json"
MAX = 12 * 1024 * 1024
HOSTS = {"www.planalto.gov.br", "planalto.gov.br", "www.in.gov.br", "in.gov.br"}
def normalized(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))

def download(entry):
    url = entry["url"]
    if urlparse(url).scheme != "https" or urlparse(url).hostname not in HOSTS:
        raise ValueError("Fonte fora da lista autorizada")
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; PublicDocumentArchive/1.0)"})
    with urlopen(req, timeout=35) as res:
        final = res.geturl()
        if urlparse(final).scheme != "https" or urlparse(final).hostname not in HOSTS:
            raise ValueError("Redirecionamento não autorizado")
        if res.headers.get_content_type() != "text/html":
            raise ValueError("Resposta não HTML")
        raw = res.read(MAX + 1)
        if len(raw) > MAX or len(raw) < 1000:
            raise ValueError("Tamanho inesperado")
        enc = res.headers.get_content_charset() or "utf-8"
        try:
            decoded = raw.decode(enc)
        except (UnicodeError, LookupError):
            decoded = raw.decode("cp1252", errors="replace")
        text = normalized(html.unescape(re.sub(r"<[^>]*>", " ", decoded)))
        text = re.sub(r"\s+", " ", text)
        number = entry["number"]
        digits = number.replace(".", "")
        if number not in text and not re.search(r"(?<!\d)" + re.escape(digits) + r"(?!\d)", text):
            raise ValueError("Número do ato não localizado")
        if entry["year"] not in text or not re.search(r"\bart\.?\s*\d+", text):
            raise ValueError("Ano ou dispositivos não localizados; possível página incompleta")
        target = DEST / (entry["slug"] + "-original.html")
        target.write_bytes(raw)
        return {"id":entry["id"], "arquivo":target.name, "status":"recuperado; revisão de completude pendente", "url_final":final, "bytes":len(raw), "sha256":hashlib.sha256(raw).hexdigest(), "coletado_utc":dt.datetime.now(dt.timezone.utc).isoformat()}

def main():
    entries = json.loads(CAT.read_text(encoding="utf-8"))
    results = []
    for e in entries:
        try:
            r = download(e)
        except Exception as exc:
            r = {"id":e["id"],"status":"falha de coleta nesta execução","erro":str(exc),"url":e["url"],"coletado_utc":dt.datetime.now(dt.timezone.utc).isoformat()}
        results.append(r)
        print(r["id"], r["status"], flush=True)
        time.sleep(0.5)
    (DEST / "inventario-coleta.json").write_text(json.dumps(results, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    ok = sum("sha256" in x for x in results)
    print(f"Recuperados: {ok}/{len(entries)}. Revise antes de publicar.")
    return 0 if ok == len(entries) else 1

if __name__ == "__main__":
    raise SystemExit(main())
