import os

TEXT = (
    "Menu Rescue: $55 a caf\u00e9. Your agent opens Google Maps, lists 300 caf\u00e9s "
    "in Austin, Texas with no readable menu photo, and emails 60 owners a day \u2014 "
    "each mail names their caf\u00e9, their best dish, and a 1-page menu sample the "
    "agent built in 9 minutes from their own Instagram photos. Day 1: 300 caf\u00e9s "
    "listed, 60 emails out, $0 spent \u2014 free Gmail, free Canva, agent free tier. "
    "Days 2\u20134: 60 more a day, 240 emails total; 60 reply, 28 say no, 20 pay, "
    "12 vanish. Day 5: the agent delivers 12 menus and Stripe payment links "
    "collect $55 each. Days 6\u20137: 8 more pay. 20 caf\u00e9s \u00d7 $55 = $1,100; "
    "Stripe takes $1.90 each, so $1,062 lands in your bank by day 7. "
    "Start tonight: tell the agent 'list 50 Austin caf\u00e9s with no menu on Google "
    "Maps.' The 20th caf\u00e9 pays before your coffee cools \u2014 the agent has "
    "already emailed the next 60."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
