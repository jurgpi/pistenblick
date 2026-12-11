"""Prüft, wann jede Webcam zuletzt ein neues Bild geliefert hat, und schreibt status.json.

Läuft in der GitHub Action (alle 30 Minuten). Die Kamera-Liste wird aus index.html gelesen
(Einträge mit type: 'img'), damit es nur eine Quelle gibt.

Pro Kamera:
- Liefert der Server einen Last-Modified-Header, gilt dieser Zeitpunkt.
- Sonst wird der Bildinhalt gehasht; ist er gleich wie beim letzten Lauf,
  bleibt der alte Zeitpunkt stehen (das Bild ist eingefroren).
Der vorherige Stand wird von der veröffentlichten Seite geladen (STATUS_URL).
"""
import email.utils
import hashlib
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; pistenblick-status/1.0)"

# Bekannte eingefrorene Bilder (Hash + Zeitstempel aus dem Bild), siehe known_frozen.json
try:
    with open(os.path.join(ROOT, "scripts", "known_frozen.json"), encoding="utf-8") as _f:
        KNOWN_FROZEN = {k: v for k, v in json.load(_f).items() if not k.startswith("_")}
except FileNotFoundError:
    KNOWN_FROZEN = {}


def now_iso():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def get(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.headers, r.read()


def cam_urls():
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    return re.findall(r"type: 'img'[^\n]*?src: '([^']+)'", html)


def previous_state():
    url = os.environ.get("STATUS_URL")
    if not url:
        return {}
    try:
        _, body = get(url, timeout=15)
        return json.loads(body).get("cams", {})
    except Exception as e:  # erster Lauf oder Seite noch ohne status.json
        print(f"kein vorheriger Stand ({e})", file=sys.stderr)
        return {}


def check(url, prev):
    checked = now_iso()
    try:
        headers, body = get(url)
        if not body or len(body) < 1000:
            raise ValueError(f"zu wenig Daten ({len(body)} Bytes)")
    except Exception as e:
        out = dict(prev)
        out.update(ok=False, checked=checked, error=str(e)[:120])
        out.setdefault("changed", None)
        return out

    digest = hashlib.sha256(body).hexdigest()[:16]
    lm = headers.get("Last-Modified")
    changed = None
    if lm:
        try:
            changed = email.utils.parsedate_to_datetime(lm).astimezone(timezone.utc).replace(microsecond=0).isoformat()
        except Exception:
            changed = None
    if not changed:
        changed = prev.get("changed") if prev.get("hash") == digest and prev.get("changed") else checked
        seed = KNOWN_FROZEN.get(url)
        if seed and seed.get("hash") == digest and seed.get("since", "9") < changed:
            changed = seed["since"]
    return {"ok": True, "changed": changed, "checked": checked, "hash": digest}


def main():
    prev = previous_state()
    cams = {u: check(u, prev.get(u, {})) for u in cam_urls()}
    out = {"generated": now_iso(), "cams": cams}
    with open(os.path.join(ROOT, "status.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    for u, s in cams.items():
        print(f"{'OK ' if s['ok'] else 'ERR'} {s.get('changed')}  {u}")


if __name__ == "__main__":
    main()
