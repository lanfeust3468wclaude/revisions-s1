"""Assemble index.html à partir de template.html, content.js et sessions.min.json, et écrit version.json."""
import hashlib
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

SRC = Path(__file__).resolve().parent
MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
lire = lambda nom: (SRC / nom).read_text(encoding="utf-8")

sessions = lire("sessions.min.json").replace("<", "\\u003c")
page = lire("template.html").replace("__SESSIONS__", sessions).replace("__CONTENT__", lire("content.js"))
version = hashlib.sha256(page.encode()).hexdigest()[:12]
d = datetime.now(ZoneInfo("Europe/Paris"))
date = f"{d.day} {MOIS[d.month - 1]} à {d:%H:%M}"
page = page.replace("__BUILD__", version).replace("__DATE__", date)
(SRC.parent / "index.html").write_text(page, encoding="utf-8")
(SRC.parent / "version.json").write_text(json.dumps({"version": version}), encoding="utf-8")
print("Version", version, date)
