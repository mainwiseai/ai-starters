# Document intake

Drop PDF invoices into a folder. This reads each one, writes the key fields to a
spreadsheet, flags the ones that need a human look, and files the PDF away. It does not
pay, approve or post anything to your accounting system.

## Try it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # paste your Claude API key
cp sample/*.pdf inbox/
python extract.py
```

Results land in `invoices.csv` and the PDFs move to `processed/`. To see the result
without running anything, open [`sample/example-invoices.csv`](sample/example-invoices.csv).

The two sample invoices are fictional. One is clean. The other has no invoice number
and a total that doesn't match its own subtotal and tax, so you can see the flags.

## What gets flagged

Two kinds of checks, and the second is done in code, not by the AI:

- **The AI's notes**: unreadable values, handwriting, more than one invoice in a file,
  or a document that isn't an invoice.
- **Arithmetic and completeness**: missing vendor, invoice number, date or total; line
  items that don't add up to the subtotal; subtotal plus tax that doesn't equal the total.

Anything flagged gets `needs_review = yes` and a plain-English reason.

## Make it yours

- The fields are listed in the `Invoice` class in `extract.py`. Add one (say,
  `payment_terms`) there and in `COLUMNS`, and it shows up in the spreadsheet.
- The same pattern works for other documents: intake forms, purchase orders,
  certificates of insurance. Change the class and the rules above it.

## Before you use real documents

- The whole PDF is sent to your AI provider. Don't send documents you aren't allowed to
  share with a vendor, and keep patient records out of it.
- Extraction is good, not perfect. Scans, handwriting and multi-page statements are
  harder. Check the numbers before you pay.
- Very large PDFs can exceed the size the API accepts in one request.

## What this starter leaves out

- Picking attachments out of an email inbox. You save the PDFs to `inbox/` yourself.
- Duplicate detection. The same invoice dropped in twice becomes two rows.
- Matching against purchase orders or vendor records.
- Creating the bill in QuickBooks, Xero or anything else.
