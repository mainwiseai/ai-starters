# Review reply drafter

Reads your customer reviews from a spreadsheet and drafts a reply to each one in your
voice. You approve, edit and post them. It never posts anything.

## Try it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # paste your Claude API key
python draft_replies.py sample/reviews.csv
```

Drafts land in `drafts.csv`. Run it again after adding reviews and it only drafts the
new ones. To see the result without running anything, open
[`sample/example-drafts.csv`](sample/example-drafts.csv).

## Make it yours

- Edit [`business.md`](business.md): your name, tone, the contact line for unhappy
  reviewers, and the facts a reply is allowed to use.
- Your reviews file needs four columns: `id`, `reviewer`, `rating`, `review`. Copy and
  paste from Google, Yelp or Facebook into a spreadsheet and save it as CSV.
- The rules the AI follows are in plain English at the top of `draft_replies.py`.
  Change them there.

## What it is careful about

- It only uses facts from your profile and the review. No invented discounts or apologies
  for things that may not have happened.
- It does not confirm private details. For healthcare, legal and financial businesses it
  does not confirm the reviewer is a client at all.
- Reviews that mention injury, pain, safety, discrimination, legal action or a refund are
  marked `needs_owner` with a note saying why. Read those yourself, and get advice before
  replying to anything that mentions a lawyer.

## What this starter leaves out

- Fetching reviews automatically. Google's Business Profile API needs an approved
  account, so this starts from a spreadsheet.
- Posting replies. You copy the approved text into the review site.
- Remembering your edits. It doesn't learn from the changes you make.
