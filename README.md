[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/HeyRdzy/first-1000-playbook-entry/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/HeyRdzy/first-1000-playbook-entry/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook — Menu Rescue

Entry for make.fun's `u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`:
a program that writes one short plan for making $1,000 in the first week with
an AI agent — the specific work the agent does, who pays, what it costs to
start, and how the money actually lands inside seven days — to
`/output/entry.txt`.

## The playbook

```
Menu Rescue: $150 a café. Your agent opens Google Maps, lists 300 cafés in Austin, Texas with no readable menu photo, and emails 60 owners a day — each mail names their café, their best dish, and a 1-page menu sample the agent built in 9 minutes from their own Instagram photos. Day 1: 300 cafés listed, 60 emails out, $0 spent — free Gmail, free Canva, agent free tier. Days 2–4: 60 more a day, 240 emails total; 24 reply, 9 say no, 8 pay, 7 vanish. Day 5: the agent delivers 5 menus and Stripe payment links collect $150 each. Days 6–7: 3 more pay. 8 cafés × $150 = $1,200; Stripe takes $4.65 each, so $1,162.80 collected by day 7 — first payout lands days 7–10. Start tonight: tell the agent 'list 50 Austin cafés with no menu on Google Maps.' Day 7, 9:04 a.m.: the 8th payment pings — $1,162.80 collected, $0 spent.
```

819 characters, 840 bytes, UTF-8 — inside the 1–900 gate.

## Why this plan

One named service ($150 Menu Rescue), one named city (Austin, Texas), one
named platform per step (Google Maps for research, Instagram photos for the
sample, Gmail for outreach, Canva for the menu, Stripe for payment). The
arithmetic is shown and leaves room for failure: 240 emails → 24 replies →
9 no, 8 pay, 7 vanish; 8 × $150 = $1,200 gross, minus Stripe's $4.65 each
($37.20) = $1,162.80 net collected by day 7 (first payout lands days 7–10).
Start cost is $0, stated with the free tools named. The agent does the
research, the outreach, the building and the delivery — the hustle does not
work without it. The first action is one sentence a reader can paste to
their agent tonight.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`. Deterministic, no network, no secrets.
