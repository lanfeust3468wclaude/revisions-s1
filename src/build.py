"""Assemble index.html à partir de template.html, content.js et sessions.min.json."""
from pathlib import Path

SRC = Path(__file__).resolve().parent
lire = lambda nom: (SRC / nom).read_text(encoding="utf-8")

sessions = lire("sessions.min.json").replace("<", "\\u003c")
page = lire("template.html").replace("__SESSIONS__", sessions).replace("__CONTENT__", lire("content.js"))
(SRC.parent / "index.html").write_text(page, encoding="utf-8")
