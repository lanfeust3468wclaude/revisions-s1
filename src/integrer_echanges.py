"""Reporte les échanges faits dans l'appli dans sessions.min.json, à lancer avant toute modification du planning.

Usage : python3 src/integrer_echanges.py progression.json   (fichier de la branche « progression »)
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

PLAN = Path(__file__).resolve().parent / "sessions.min.json"
JOURS = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
MOIS = {12: "déc.", 1: "janv."}


def empreinte(plan):
    """Même calcul que PLANV dans template.html."""
    h = 5381
    for s in plan:
        for c in s["id"] + s["d"] + s["s"] + s["e"]:
            h = (h * 33 ^ ord(c)) & 0xFFFFFFFF
    chiffres = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = ""
    while h:
        h, r = divmod(h, 36)
        out = chiffres[r] + out
    return out or "0"


def minutes(h):
    return int(h[:2]) * 60 + int(h[3:])


plan = json.loads(PLAN.read_text(encoding="utf-8"))
resume = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")).get("resume", {})
creneaux = resume.get("creneaux", {})
if not creneaux:
    sys.exit("Aucun échange à intégrer.")
if resume.get("version") != empreinte(plan):
    sys.exit("Les échanges portent sur une autre version du planning : rien n'a été modifié.")

for s in plan:
    if s["id"] not in creneaux:
        continue
    d, debut, fin = creneaux[s["id"]].split()
    ecart = minutes(debut) - minutes(s["s"])

    def decale(m):
        n = minutes(m[0]) + ecart
        return f"{n // 60:02d}:{n % 60:02d}"

    s["x"] = "\n".join(
        re.sub(r"\b\d\d:\d\d\b", decale, ligne) if ligne.startswith(("🍅", "  •")) else ligne
        for ligne in s["x"].split("\n")
    )
    s["d"], s["s"], s["e"] = d, debut, fin
    print(f"{d} {debut} {s['m']} {s['t']}")

plan.sort(key=lambda s: (s["d"], s["s"]))
suivante = {}
for s in reversed(plan):
    q = suivante.get(s["m"])
    if q:
        j = date.fromisoformat(q["d"])
        quand = f"{JOURS[j.weekday()]} {j.day} {MOIS[j.month]} à {q['s']}"
        s["x"] = re.sub(r"(Prochaine séance : ).*? à \d\d:\d\d", lambda m: m[1] + quand, s["x"])
    suivante[s["m"]] = s
PLAN.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
