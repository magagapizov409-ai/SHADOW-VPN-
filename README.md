# SHADOW VPN — Telegram bot MVP

This is a starter project, not a live VPN service. It includes a Russian-language Telegram bot,
a subscription catalogue, and a SQLite database. Payments and real VPN provisioning are not
connected, so it will not charge users or issue fake VPN keys.

## Setup
1. Install Python 3.11+.
2. Create a Telegram bot with BotFather.
3. Copy `.env.example` to `.env` and set `BOT_TOKEN`.
4. Run `pip install -r requirements.txt`.
5. Run `python -m app.bot`.

## Included
- STANDARD monthly: 130 RUB / 30 days
- PREMIUM monthly: 180 RUB / 30 days
- STANDARD yearly: 1,000 RUB / 365 days
- STANDARD two years: 2,000 RUB / 730 days
- Additional member price: 15 RUB/month
- Planned clients: Happ and INCY

Annual/two-year PREMIUM prices remain unconfirmed.

## Required before real sales
Connect a payment provider with verified server-side webhooks; connect a VPN provisioning
control plane; test actual Happ/INCY import compatibility; add HTTPS, backups, monitoring,
rate limits, privacy notice, terms, cancellation/refund flow, and security review. "Unlimited"
users means no fixed product cap, not infinite server capacity. A responsible adult may need to
own payment-provider, hosting, and business accounts.
