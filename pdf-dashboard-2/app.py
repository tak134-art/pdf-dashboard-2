from flask import Flask, render_template, send_from_directory, abort
import os

app = Flask(__name__)

# ─────────────────────────────────────────────────────────────────────────────
#  EDIT THIS LIST to add / remove / rename your PDFs.
#
#  Each entry needs 4 fields:
#    "title"    — display name shown in sidebar and calendar
#    "file"     — exact filename inside the pdfs/ folder
#    "category" — groups entries under collapsible sidebar sections
#    "date"     — the calibration date in YYYY-MM-DD format (e.g. "2025-03-14")
#                 Leave as "" if the PDF has no specific date.
# ─────────────────────────────────────────────────────────────────────────────
PDF_ENTRIES = [
    {"title": "2026_01_06_BRAD_AISAPM",        "file": "PlotLoopPattern.pdf",        "category": "BRAD - Bradley Beach, NJ",       "date": "2026-01-06"},
    {"title": "2026_01_20_MRCH_AISAPM",            "file": "PlotLoopPattern 2.pdf",            "category": "MRCH - Moriches, NY",       "date": "2026-01-20"},
    {"title": "2026_01_20_PORT_AutoAPM",            "file": "PlotLoopPattern 3.pdf",            "category": "PORT - Port Monmouth, NJ",       "date": "2026-01-20"},
    {"title": "2026_01_27_BRAD_AISAPM",           "file": "PlotLoopPattern 4.pdf",           "category": "BRAD - Bradley Beach, NJ",       "date": "2026-01-27"},
    {"title": "2026_01_28_BRAD_AISAPM",  "file": "PlotLoopPattern 5.pdf",  "category": "BRAD - Bradley Beach, NJ",       "date": "2026-01-28"},
    {"title": "2026_01_29_BRMR_AISAPM",        "file": "PlotLoopPattern 6.pdf",        "category": "BRMR - Brigantine, NJ",       "date": "2026-01-29"},
    {"title": "2026_01_30_BLCK_AISAPM",   "file": "PlotLoopPattern 7.pdf",            "category": "BLCK - Block Island, RI",       "date": "2026-01-30"},
    {"title": "2026_01_30_BRMR_AISAPM",        "file": "PlotLoopPattern 8.pdf",        "category": "BRMR - Brigantine, NJ",       "date": "2026-01-30"},
    {"title": "2026_01_30_NANT_PFSAPM",            "file": "PlotLoopPattern 9.pdf",            "category": "NANT - Nantucket, MA",       "date": "2026-01-30"},
    {"title": "2026_02_03_RATH_AutoAPM",            "file": "PlotLoopPattern 10.pdf",            "category": "RATH - Strathmere, NJ",       "date": "2026-02-03"},
    {"title": "2026_02_03_SEAB_AISAPM",           "file": "PlotLoopPattern 11.pdf",           "category": "SEAB - Sea Bright, NJ",       "date": "2026-02-03"},
    {"title": "2026_02_04_AMAG_AISAPM",  "file": "PlotLoopPattern 12.pdf",  "category": "AMAG - Amagansett, NY",       "date": "2026-02-04"},
    {"title": "2026_02_04_BRIG_AISAPM",        "file": "PlotLoopPattern 13.pdf",        "category": "BRIG - Brigantine, NJ",       "date": "2026-02-04"},
    {"title": "2026_02_04_LOVE_AISAPM",   "file": "PlotLoopPattern 14.pdf",            "category": "LOVE - Loveladies, NJ",       "date": "2026-02-04"},
    {"title": "2026_02_19_RATH_AISAPM",        "file": "PlotLoopPattern 15.pdf",        "category": "RATH - Strathmere, NJ",       "date": "2026-02-19"},
    {"title": "2026_03_02_BRMR_AISAPM",            "file": "PlotLoopPattern 16.pdf",            "category": "BRMR - Brigantine, NJ",       "date": "2026-03-02"},
    {"title": "2026_03_05_WILD_AISAPM",            "file": "PlotLoopPattern 17.pdf",            "category": "WILD - Wildwood, NJ",       "date": "2026-03-05"},
    {"title": "2026_03_12_WILD_AISAPM",           "file": "PlotLoopPattern 18.pdf",           "category": "WILD - Wildwood, NJ",       "date": "2026-03-12"},
    {"title": "2026_03_30_BRMR_AISAPM",  "file": "PlotLoopPattern 19.pdf",  "category": "BRMR - Brigantine, NJ",       "date": "2026-03-30"},
    {"title": "2026_03_31_BRAD_AISAPM",        "file": "PlotLoopPattern 20.pdf",        "category": "BRAD - Bradley Beach, NJ",       "date": "2026-03-31"},
    {"title": "2026_03_31_WILD_AISAPM",   "file": "PlotLoopPattern 21.pdf",            "category": "WILD - Wildwood, NJ",       "date": "2026-03-31"},
    {"title": "2026_04_06_CMPT_AISAPM",        "file": "PlotLoopPattern 22.pdf",        "category": "CMPT - Cape May Point, NJ",       "date": "2026-04-06"},
    {"title": "2026_04_07_BRAD_AISAPM",            "file": "PlotLoopPattern 23.pdf",            "category": "BRAD - Bradley Beach, NJ",       "date": "2026-04-07"},
    {"title": "2026_04_07_WOOD_AISAPM",            "file": "PlotLoopPattern 24.pdf",            "category": "WOOD - North Wildwood, NJ",       "date": "2026-04-07"},
    {"title": "2026_04_08_WOOD_AISAPM",           "file": "PlotLoopPattern 25.pdf",           "category": "WOOD - North Wildwood, NJ",       "date": "2026-04-08"},
    {"title": "2026_04_20_SEAB_AISAPM",  "file": "PlotLoopPattern 26.pdf",  "category": "SEAB - Sea Bright, NJ",       "date": "2026-04-20"},
    {"title": "2026_04_22_OLDB_PFS",        "file": "PlotLoopPattern 27.pdf",        "category": "OLDB - Old Bridge, NJ",       "date": "2026-04-22"},
    {"title": "2026_04_27_LOVE_AISAPM",   "file": "PlotLoopPattern 28.pdf",            "category": "LOVE - Loveladies, NJ",       "date": "2026-04-27"},
    {"title": "2026_05_11_OLDB_AISAPM",           "file": "PlotLoopPattern 29.pdf",           "category": "OLDB - Old Bridge, NJ",       "date": "2026-05-11"},
    {"title": "2026_05_18_SEAB_AutoAPM",  "file": "PlotLoopPattern 30.pdf",  "category": "SEAB - Sea Bright, NJ",       "date": "2026-05-18"},
    {"title": "2026_05_26_NAUS_PFSAPM",        "file": "PlotLoopPattern 31.pdf",        "category": "NAUS - Nauset Bay, MA",       "date": "2026-05-26"},
    {"title": "2026_06_02_AMAG_AISAPM",   "file": "PlotLoopPattern 32.pdf",            "category": "AMAG - Amagansett - NY",       "date": "2026-06-02"},
]

def build_sidebar():
    """Group entries by category for the sidebar."""
    categories = {}
    for entry in PDF_ENTRIES:
        cat = entry.get("category", "General")
        categories.setdefault(cat, []).append(entry)
    return categories

def build_cat_colors():
    """Assign a consistent color index (0-5) to each category."""
    seen = {}
    idx = 0
    for entry in PDF_ENTRIES:
        cat = entry.get("category", "General")
        if cat not in seen:
            seen[cat] = idx % 6
            idx += 1
    return seen

@app.route("/")
def index():
    categories  = build_sidebar()
    cat_colors  = build_cat_colors()
    first = PDF_ENTRIES[0] if PDF_ENTRIES else None
    return render_template("index.html",
                           categories=categories,
                           cat_colors=cat_colors,
                           pdf_entries=PDF_ENTRIES,
                           active=first)

@app.route("/view/<filename>")
def view_pdf(filename):
    allowed = {e["file"] for e in PDF_ENTRIES}
    if filename not in allowed:
        abort(404)
    categories = build_sidebar()
    cat_colors = build_cat_colors()
    active = next((e for e in PDF_ENTRIES if e["file"] == filename), None)
    return render_template("index.html",
                           categories=categories,
                           cat_colors=cat_colors,
                           pdf_entries=PDF_ENTRIES,
                           active=active)

@app.route("/pdfs/<filename>")
def serve_pdf(filename):
    allowed = {e["file"] for e in PDF_ENTRIES}
    if filename not in allowed:
        abort(404)
    return send_from_directory("pdfs", filename)

if __name__ == "__main__":
    app.run(debug=True)
