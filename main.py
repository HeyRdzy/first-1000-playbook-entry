import os

TEXT = (
    "Menu Rescue: $150 a caf\u00e9. Your agent opens Google Maps, lists 300 caf\u00e9s "
    "in Austin, Texas with no readable menu photo, and emails 60 owners a day \u2014 "
    "each mail names their caf\u00e9, their best dish, and a 1-page menu sample the "
    "agent built in 9 minutes from their own Instagram photos. Day 1: 300 caf\u00e9s "
    "listed, 60 emails out, $0 spent \u2014 free Gmail, free Canva, agent free tier. "
    "Days 2\u20134: 60 more a day, 240 emails total; 24 reply, 9 say no, 8 pay, "
    "7 vanish. Day 5: the agent delivers 5 menus and Stripe payment links "
    "collect $150 each. Days 6\u20137: 3 more pay. 8 caf\u00e9s \u00d7 $150 = $1,200; "
    "Stripe takes $4.65 each, so $1,162.80 collected by day 7 \u2014 first payout "
    "lands days 7\u201310. Start tonight: tell the agent 'list 50 Austin caf\u00e9s with "
    "no menu on Google Maps.' Day 7, 9:04 a.m.: the 8th payment pings \u2014 "
    "$1,162.80 collected, $0 spent."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
