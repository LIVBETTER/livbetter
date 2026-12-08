import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
OUT = sys.argv[3] if len(sys.argv) > 3 else "email.html"
T = sys.argv[4] if len(sys.argv) > 4 else "../2026-12-01-gift-of-feeling-better/"

GC = "https://www.joinlivbetter.com/gift-cards"
INK = "#1B1F14"; BODY = "#4A4E40"

TERMS = ("Gift cards can be used on any LIVBETTER treatment and are sent by email. They cannot be used with independent practitioners. "
         "The Discovery is for new clients. Prices are correct at the time of sending. Treatments are for over-18s only. T&amp;Cs apply.")

r = stripes_top()
r += band(MOSS, img(U, "1_hero.jpg",
    "Last-minute gifts. Still shopping? There's still time. A digital gift card lands in their inbox in minutes, from £30, any amount, any treatment. Or pick up a stocking filler, from £12, before we close on 24 December.", GC))
r += button(MOSS, "Buy a gift card", GC, "6px 20px 40px")
r += tear(T, "t2_mp.png", PAPER)
r += band(PAPER, img(U, "2_giftcard.gif", "A LIVBETTER digital gift card, from £30, sent in minutes, sparkling.", GC), "10px 0 0")
r += band(PAPER, img(U, "3_stocking.jpg",
    "Stocking fillers, small and very well received. Pick them up at the desk at 56 London End. Collagel+ Face Mask £12. LIVBETTER KeepCup £25. Solar Dew SPF 30 £58. Resurface and Repair Pads £75."))
r += band(PAPER, img(U, "3b_hydropeptide.jpg", "HydroPeptide favourites, the professional skincare we use in clinic, to take home. Exfoliating Cleanser £42. Power Lift £94. Collagen Reactivate PM £115. Power Serum £131."))
r += text(PAPER, f'<span style="display:block;font-family:{SANS};font-size:15px;line-height:24px;color:{BODY};">Open until <b style="color:{INK};">Wednesday 23 December</b>. Call <a href="tel:+441494313616" style="color:{INK};text-decoration:none;white-space:nowrap;">01494 313616</a> to put something aside.</span>',
          "padding:0 40px 40px;")
r += tear(T, "t2_pm.png", MOSS)
r += band(MOSS, img(U, "4_experiences.jpg",
    "Or give an experience: gifts they'll book themselves. Put any of these on a gift card, in any amount. The Discovery, four signature therapies in one visit, £129. HBOT DUO for two, sixty minutes, £130. Infrared sauna for two, thirty minutes, £40. Juice Club, start the new year right with cold-pressed juices every week, from £24 a week. Coffee Subscription, a coffee every weekday at The LIV Café, £30 a month.", GC))
r += button(MOSS, "Give a gift card", GC, "10px 20px 44px")
r += tear(T, "t2_mp.png", PAPER)
r += text(PAPER,
    f'<span style="display:block;font-family:{SANS};font-size:11px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#6B7A2A;">Christmas hours</span>'
    f'<span style="display:block;font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-size:24px;line-height:32px;color:{INK};padding-top:12px;">Closed Thursday 24 December<br>to Friday 1 January</span>'
    f'<span style="display:block;font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-style:italic;font-size:18px;line-height:28px;color:{BODY};padding-top:6px;">We reopen on Saturday 2 January.</span>',
    "padding:34px 30px 10px;")
r += footer(F, "paper", TERMS)

html = page("There's still time", "Digital gift cards in minutes, and stocking fillers from £12 before we close on 24 December.", r)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
open(OUT, "w").write(html)
print("wrote", OUT)
