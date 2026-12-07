# Missed-call text-back

When a call to your business goes unanswered, the caller gets a text within seconds.
When they reply, you get a text with a one-line summary, how urgent it is, and a
suggested reply. A person at your business sends the actual answer.

## How it works

1. You buy a Twilio phone number and publish it (or forward your existing number to it).
2. A call comes in. Twilio asks this app what to do, and the app says "ring the real
   business phone for 20 seconds".
3. If nobody picks up, the app texts the caller your message and writes a row to `leads.csv`.
   The same number is texted at most once every 24 hours.
4. If the caller texts back, Claude writes a summary, an urgency level (emergency, today
   or routine) and a suggested reply. The app texts those to the owner's phone.
5. If the AI step fails, the owner still gets the customer's raw message.

The AI never texts the customer. Every request is checked for Twilio's signature, so
strangers can't trigger texts by calling your web address.

## Set up

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # fill in every value
pytest                   # runs without Twilio or an API key
flask --app app run --port 5050
```

The app has to be reachable from the internet over https. For a first test, a tunnel
such as ngrok or cloudflared works. For real use, host it somewhere that stays on.
Set `PUBLIC_BASE_URL` in `.env` to that address.

In the Twilio console, on your phone number:

- **A call comes in** → Webhook, `POST`, `https://your-address/voice`
- **A message comes in** → Webhook, `POST`, `https://your-address/sms`

Then call the Twilio number from another phone and let it ring out.

## Before you text real customers

- US carriers require business texting to be registered (A2P 10DLC) before messages
  are delivered reliably. Twilio walks you through it. It takes days, not minutes.
- This sends one text in reply to someone who just called you, and the sample message
  includes opt-out wording. Rules on business texting vary and change. This is not
  legal advice: check what applies to you.
- Twilio handles STOP and HELP replies on its side.
- `leads.csv` holds phone numbers and messages. Treat it as customer data.

## What this starter leaves out

- Voicemail. A caller who doesn't text back leaves no message.
- Business hours. It behaves the same at 2pm and 2am.
- A database. Leads go to a CSV file on the server's disk, which many hosts erase on redeploy.
- Your CRM. Nothing is created in your job or customer system.
- Sending the suggested reply for you after you approve it.

## What was tested

`pytest` covers signature checking, call forwarding, the one-text-per-day rule, the
owner alert and the fallback when the AI step fails. Those tests use signed fake
requests. This code has not been run here against a live Twilio number, so expect to
adjust settings on your first real call.
