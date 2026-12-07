# Mainwise AI Starters

Four small, working AI projects a small business can run and change. Each one is a
single Python file you can read in ten minutes, with sample data so you can see it
work before you point it at anything real.

| Project | What it does | You need |
| --- | --- | --- |
| [Missed-call text-back](missed-call-textback/) | Texts callers you couldn't answer, logs the lead, and sends you a summary and suggested reply when they text back | Twilio number, Claude API key, somewhere to host a small web app |
| [Review reply drafter](review-reply-drafter/) | Drafts a reply to each customer review for you to approve and post | Claude API key |
| [Estimate follow-up drafter](estimate-follow-up/) | Finds open quotes that are due for a follow-up and drafts the text and email | Claude API key |
| [Document intake](document-intake/) | Reads PDF invoices into a spreadsheet and flags the ones that don't add up | Claude API key |

## What these are, and aren't

They are starters. Each one shows the core of a real automation with the risky
parts left to a person: nothing here sends a message to a customer, posts a reply,
or pays a bill on its own. The AI drafts and sorts. You decide.

They are not finished products. A production version connects to your CRM, phone
system or accounting software, handles errors and retries, keeps an audit trail and
gets monitored. Each project's README lists what it leaves out.

## Quick start

You need Python 3.10 or newer and a Claude API key from
[platform.claude.com](https://platform.claude.com).

```bash
git clone https://github.com/mainwiseai/ai-starters.git
cd ai-starters/review-reply-drafter
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then paste your API key into .env
python draft_replies.py sample/reviews.csv
```

The other projects work the same way. Each folder is self-contained, so you can
copy just the one you want.

## Cost

You pay Anthropic for what the AI reads and writes. Each review, quote or invoice is
one short request. The scripts use Claude's most capable model by default; set
`ANTHROPIC_MODEL` in `.env` to a smaller model to spend less on simple, high-volume
work. Check current prices on Anthropic's pricing page before running a large batch.

## Before you use real data

- Keep `.env` and the generated files out of git. The `.gitignore` here already does.
- Read what your AI provider does with the data you send. Don't send patient records,
  card numbers or anything you are not allowed to share with a vendor.
- AI makes mistakes. Read every draft before it goes to a customer, and check
  extracted numbers before you pay anything.
- Texting customers is regulated in the US. See the notes in the missed-call project.

## How these were tested

The three scripts were run against the sample data in each folder with a live Claude
model, and the outputs are saved under each `sample/` folder so you can see them
without running anything. The missed-call app has automated tests that sign requests
the way Twilio does; it has not been tested here against a live phone number.

## Want one of these built into your business?

[Mainwise](https://mainwiseai.com) sets up AI for small businesses in the tools they
already use. You can try related live demos at
[mainwiseai.com/tools](https://mainwiseai.com/tools) or write to hello@mainwiseai.com.

## License

MIT. Use it, change it, ship it. No warranty.
