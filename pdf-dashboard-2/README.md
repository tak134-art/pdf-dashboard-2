# Data Plot Viewer — Setup Guide

A clean Flask-powered website with an interactive sidebar for browsing data plot PDFs.

---

## 1. Install dependencies

```bash
pip install flask
```

---

## 2. Add your PDFs

Drop all your `.pdf` files into the `pdfs/` folder:

```
pdf-dashboard/
└── pdfs/
    ├── sales_overview.pdf
    ├── q1_revenue.pdf
    └── ...
```

---

## 3. Register your PDFs in app.py

Open `app.py` and edit the `PDF_ENTRIES` list near the top:

```python
PDF_ENTRIES = [
    {"title": "My First Plot",   "file": "my_first_plot.pdf",   "category": "Category A"},
    {"title": "Another Chart",   "file": "another_chart.pdf",   "category": "Category A"},
    {"title": "Quarterly Data",  "file": "quarterly_data.pdf",  "category": "Category B"},
]
```

- **title** — the display name shown in the sidebar and header
- **file** — exact filename inside the `pdfs/` folder
- **category** — groups entries under collapsible sidebar sections

---

## 4. Run the server

```bash
python app.py
```

Then open your browser to: **http://127.0.0.1:5000**

---

## Features

| Feature | Detail |
|---|---|
| Collapsible sidebar categories | Click the category header to expand/collapse |
| Instant PDF switching | Clicking a link swaps the viewer without a page reload |
| Search / filter | Type in the top-right search box to filter by title or category |
| Open in new tab | Button in the viewer header |
| Download | Download button in the viewer header |
| Mobile responsive | Hamburger menu on small screens |

---

## Customisation tips

- **Add more categories**: just use a new `"category"` string in `PDF_ENTRIES`
- **Reorder**: entries appear in the order listed in `PDF_ENTRIES`
- **Rename the site**: edit the `<div class="logo">` in `templates/index.html`
- **Change accent color**: edit the `--accent` CSS variable at the top of `index.html`
