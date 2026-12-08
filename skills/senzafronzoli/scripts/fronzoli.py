#!/usr/bin/env python3
"""Senzafronzoli: trova nel codice i segni di un'interfaccia «fatta con l'AI» e le frasi fatte dei testi italiani.

Uso:
    python3 fronzoli.py src/                 # rapporto in Markdown
    python3 fronzoli.py src/ --json
    python3 fronzoli.py pagina.html --solo testi

Legge HTML, CSS, JSX/TSX, Vue, Svelte, Astro, Markdown. Solo libreria standard.
Esce con codice 1 se l'indice di fronzoli supera la soglia (predefinita 3 segni ogni 100 righe).
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

DATI = Path(__file__).resolve().parent.parent / "dati" / "frasi.csv"
ESTENSIONI = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".md", ".mdx"}
SALTA = {"node_modules", ".next", "dist", "build", ".git", "out", ".svelte-kit", "coverage"}

# (id, gruppo, schema, cosa, correzione)
SEGNI_UI = [
    ("gradiente-viola", "colore",
     r"(?:from|via|to)-(?:violet|purple|indigo|fuchsia|pink)-\d{3}|linear-gradient\([^)]*(?:#7c3aed|#8b5cf6|#a855f7|#6366f1|#ec4899|violet|purple)",
     "gradiente viola, indaco o fucsia", "una superficie neutra; il colore solo dove ha un significato"),
    ("testo-gradiente", "colore", r"bg-clip-text|background-clip\s*:\s*text",
     "testo a gradiente", "testo pieno nel colore del testo principale"),
    ("bagliore", "colore",
     r"shadow-\[0_0_\d+px|box-shadow\s*:\s*0\s+0\s+\d+px[^;]*rgba?\(\s*(?:139|168|99|236|59)|drop-shadow-\[0_0|shadow-(?:violet|purple|indigo|fuchsia|pink|blue)-\d{3}",
     "bagliore colorato (glow)", "profondità con un passo di superficie e un filetto sottile"),
    ("macchie", "colore", r"blur-3xl|blur-\[1\d\dpx\]|filter\s*:\s*blur\(\s*\d{2,}px",
     "macchie sfocate di colore dietro i contenuti", "togli; se serve un'immagine, che sia del prodotto"),
    ("vetro", "colore", r"backdrop-blur|backdrop-filter\s*:\s*blur",
     "vetro smerigliato decorativo", "superficie piena; il vetro solo sopra contenuti che scorrono"),
    ("maiuscoletto", "tipografia", r"uppercase[^\"'`]*tracking-(?:wide|wider|widest|\[)|tracking-(?:wider|widest)[^\"'`]*uppercase|letter-spacing\s*:\s*0?\.[2-9]em|text-transform\s*:\s*uppercase[^}]*letter-spacing\s*:\s*[2-9]px",
     "etichette in maiuscolo spaziato", "minuscole normali, spaziatura zero"),
    ("pesi-estremi", "tipografia", r"font-(?:black|extrabold)\b|font-weight\s*:\s*(?:800|900)",
     "titoli a peso 800-900", "peso 500-600 e la dimensione per la gerarchia"),
    ("pulsazione", "movimento", r"animate-(?:pulse|ping|bounce)\b|animation\s*:[^;]*infinite",
     "elementi che pulsano o rimbalzano all'infinito", "fermi; il movimento solo in risposta a un'azione"),
    ("scintille", "icone", "✨|sparkles?\\b|Sparkles",
     "scintille ✨ per indicare l'AI", "togli, o un'icona semplice solo dove spiega qualcosa"),
    ("emoji-ui", "icone", "[\U0001F300-\U0001FAFF\u2600-\u2727\u2729-\u27BF]",
     "emoji usate come icone o decorazione", "un set di icone a linea, oppure niente"),
    ("pillola-nuovo", "icone", r">\s*(?:New|Nuovo|NEW|NUOVO|Beta|BETA)\s*[!✨🔥]*\s*<",
     "badge «Nuovo» decorativi", "solo se la novità è vera e datata"),
    ("raggi-enormi", "forma", r"rounded-(?:3xl|\[(?:2[4-9]|[3-9]\d)px\])|border-radius\s*:\s*(?:2[4-9]|[3-9]\d)px",
     "angoli molto arrotondati ovunque", "due o tre raggi: piccolo, medio, pieno solo per le pillole"),
    ("saluto", "testi", r"(?:Welcome back|Bentornat[oa])[^<\n]{0,30}[!👋]",
     "titolo-saluto («Bentornato, Mario! 👋»)", "il titolo dice la pagina o il periodo: «Ordini di dicembre»"),
    ("esclamazioni", "testi", r"!!+|![^\s<\"'`]{0,3}!",
     "punti esclamativi a raffica", "frase piana"),
    ("percentuale-nuda", "testi", r"[+-]\d+(?:[.,]\d+)?%\s*(?:!|<|$)",
     "variazioni senza riferimento («+12%»)", "«+12% rispetto a novembre»"),
    ("hype-inglese", "testi", r"\b(?:supercharge|seamless(?:ly)?|unlock|revolutioni[sz]e|next[- ]level|game[- ]changer|effortless(?:ly)?|cutting[- ]edge)\b",
     "parole di lancio in inglese", "che cosa fa davvero, in italiano"),
    ("lineette", "testi", r"\s—\s[^—\n]{2,80}\s—\s",
     "incisi con la lineetta lunga a ripetizione", "virgole o due frasi; la lineetta una volta, se serve"),
    ("non-solo-ma", "testi", r"[Nn]on solo\b[^.\n]{1,60}\bma anche\b",
     "costruzione «non solo... ma anche»", "dì la cosa più importante e basta"),
]


@dataclass
class Segno:
    file: str
    riga: int
    id: str
    gruppo: str
    cosa: str
    correzione: str
    estratto: str


def frasi() -> list[dict[str, str]]:
    with open(DATI, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def elenco_file(radice: Path) -> list[Path]:
    if radice.is_file():
        return [radice]
    return sorted(f for f in radice.rglob("*") if f.suffix in ESTENSIONI and not SALTA.intersection(f.parts) and f.is_file())


def visibile(riga: str) -> str:
    """Toglie i tag per cercare le frasi solo nel testo che si legge."""
    return re.sub(r"<[^>]+>", " ", riga)


def esamina(percorso: str, testo: str, gruppi: set[str]) -> list[Segno]:
    trovati: list[Segno] = []
    righe = testo.splitlines()
    schemi_ui = [(i, g, re.compile(s), c, k) for i, g, s, c, k in SEGNI_UI if g in gruppi or (g == "testi" and "testi" in gruppi)]
    schemi_frasi = []
    if "testi" in gruppi:
        for r in frasi():
            if r["frase"] == "inoltre":
                continue
            schema = re.compile(r"\b" + re.escape(r["frase"]).replace(r"\ ", r"\s+") + r"\b", re.I)
            schemi_frasi.append((schema, r))
    for n, riga in enumerate(righe, 1):
        for id_, g, schema, cosa, corr in schemi_ui:
            m = schema.search(riga)
            if m:
                trovati.append(Segno(percorso, n, id_, g, cosa, corr, m.group(0)[:60]))
        if schemi_frasi:
            leggibile = visibile(riga)
            for schema, r in schemi_frasi:
                m = schema.search(leggibile)
                if m:
                    trovati.append(Segno(percorso, n, "frase", "testi", f"«{r['frase']}»: {r['perche']}",
                                         r["alternativa"], m.group(0)))
    return trovati


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("radice", help="file o cartella")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--solo", choices=["ui", "testi"], help="limita il controllo all'interfaccia o ai testi")
    ap.add_argument("--soglia", type=float, default=3.0, help="segni ogni 100 righe oltre cui uscire con errore")
    a = ap.parse_args()
    radice = Path(a.radice)
    if not radice.exists():
        print(f"{a.radice} non esiste", file=sys.stderr)
        return 2
    tutti = {g for _, g, *_ in SEGNI_UI}
    gruppi = {"testi"} if a.solo == "testi" else (tutti - {"testi"}) if a.solo == "ui" else tutti

    segni: list[Segno] = []
    righe_tot = 0
    for f in elenco_file(radice):
        testo = f.read_text(encoding="utf-8", errors="replace")
        righe_tot += max(1, testo.count("\n"))
        segni += esamina(str(f), testo, gruppi)
    indice = round(100 * len(segni) / max(righe_tot, 1), 1)

    if a.json:
        print(json.dumps({"righe": righe_tot, "segni": len(segni), "indice": indice,
                          "dettaglio": [asdict(s) for s in segni]}, ensure_ascii=False, indent=2))
    else:
        print(f"# Fronzoli · `{a.radice}`\n")
        print(f"**{len(segni)} segni** in {righe_tot} righe · indice **{indice}** ogni 100 righe "
              f"({'da sfrondare' if indice > a.soglia else 'sotto la soglia di ' + str(a.soglia)})\n")
        per_gruppo: dict[str, list[Segno]] = {}
        for s in segni:
            per_gruppo.setdefault(s.gruppo, []).append(s)
        for gruppo in ("colore", "tipografia", "icone", "forma", "movimento", "testi"):
            if gruppo not in per_gruppo:
                continue
            print(f"## {gruppo.capitalize()} ({len(per_gruppo[gruppo])})")
            for s in per_gruppo[gruppo]:
                print(f"- `{Path(s.file).name}:{s.riga}` {s.cosa} → {s.correzione}  \n  `{s.estratto}`")
            print()
        if not segni:
            print("Nessun fronzolo trovato. Guarda comunque la pagina: lo script vede il codice, non il gusto.")
    return 1 if indice > a.soglia else 0


if __name__ == "__main__":
    sys.exit(main())
