# Estimate follow-up drafter

Reads your open quotes from a spreadsheet, picks the ones that are due for a follow-up,
and drafts a text and an email for each. You review and send them. It never sends anything.

## Try it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # paste your Claude API key
python draft_followups.py sample/quotes.csv --today 2026-12-06
```

Drafts land in `followups.md`. The `--today` flag is only there so the sample dates line
up; leave it off for real use. To see the result without running anything, open
[`sample/example-followups.md`](sample/example-followups.md).

## Which quotes get a follow-up

The rules are in code, not left to the AI, so they are predictable:

- `status` is `open`
- the quote was sent at least 3 days ago (`--first-after`)
- you haven't contacted them in the last 7 days (`--gap`)

After you send a follow-up, put today's date in `last_contact` so it isn't drafted again
next week. Mark quotes `won` or `lost` to stop following up.

## Make it yours

- Edit [`business.md`](business.md): who signs the messages, your phone number, and any
  offer you actually want mentioned.
- Your quotes file needs these columns: `customer`, `job`, `amount`, `sent_date`,
  `last_contact`, `status`, `notes`. Dates are `YYYY-MM-DD`. Most field-service and
  quoting software can export something close to this.
- The more specific the `notes`, the better the message. "Asked about financing" beats
  an empty cell.

## What it is careful about

No fake urgency, and no invented discounts, deadlines or availability. An offer only
appears if you put it in the notes or the business file. The price is not repeated
unless the notes say the customer asked about it.

## What this starter leaves out

- Sending. You copy the text into your phone or email.
- Reading quotes from your software directly, and writing `last_contact` back.
- Stopping automatically when a customer replies or books.
- Opt-outs. If someone asks you to stop, mark the quote `lost`.

`pytest` checks the "which quotes are due" rules and needs no API key.
