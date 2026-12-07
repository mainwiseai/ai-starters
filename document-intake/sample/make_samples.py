"""Generates the fictional sample invoices in this folder.

Only needed if you want to regenerate them:  pip install fpdf2 && python make_samples.py
"""

from pathlib import Path

from fpdf import FPDF

HERE = Path(__file__).parent


def invoice(filename, vendor, number, inv_date, due, po, lines, tax, total_override=None):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 18)
    pdf.cell(0, 10, vendor, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, "1200 Example Way, Springfield (fictional sample)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 8, "INVOICE", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    for label, value in [("Invoice #", number), ("Invoice date", inv_date), ("Due date", due), ("PO #", po)]:
        if value:
            pdf.cell(0, 6, f"{label}: {value}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 6, "Bill to: Northside Plumbing (fictional sample)", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 11)
    for text, width in [("Description", 90), ("Qty", 20), ("Unit price", 35), ("Amount", 35)]:
        pdf.cell(width, 8, text, border=1)
    pdf.ln()
    pdf.set_font("Helvetica", "", 11)
    subtotal = 0.0
    for description, qty, unit in lines:
        amount = qty * unit
        subtotal += amount
        pdf.cell(90, 8, description, border=1)
        pdf.cell(20, 8, f"{qty:g}", border=1)
        pdf.cell(35, 8, f"${unit:,.2f}", border=1)
        pdf.cell(35, 8, f"${amount:,.2f}", border=1)
        pdf.ln()
    pdf.ln(4)
    total = total_override if total_override is not None else subtotal + tax
    for label, value in [("Subtotal", subtotal), ("Tax", tax), ("Total due", total)]:
        pdf.cell(145, 7, label, align="R")
        pdf.cell(35, 7, f"${value:,.2f}", align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.output(str(HERE / filename))


invoice(
    "acme-supply-10482.pdf",
    "Acme Pipe & Supply Co.",
    "10482",
    "November 18, 2026",
    "December 18, 2026",
    "NP-2291",
    [("3/4 in. copper pipe, type L, 10 ft", 12, 38.50), ("1/2 in. PEX-A tubing, 100 ft coil", 3, 62.00), ("Brass ball valve, 3/4 in.", 8, 14.25)],
    61.84,
)
# Deliberately wrong total and no invoice number, to show the review flags.
invoice(
    "brightline-electric.pdf",
    "Brightline Electric Wholesale",
    "",
    "11/25/2026",
    "",
    "",
    [("20A GFCI outlet, white", 10, 18.90), ("12/2 NM-B cable, 250 ft", 2, 142.00)],
    37.84,
    total_override=530.00,
)
print("Wrote sample invoices.")
