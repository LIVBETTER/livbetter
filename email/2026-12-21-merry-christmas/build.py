import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
OUT = sys.argv[3] if len(sys.argv) > 3 else "email.html"
T = sys.argv[4] if len(sys.argv) > 4 else "../2026-12-01-gift-of-feeling-better/"

HP = "https://www.joinlivbetter.com/hbot-packs"
WA = "https://wa.me/447517271951"

TERMS = ("HBOT packs: offer runs until 24 December 2026. Buy a pack of 5, 10 or 20 sessions and get 1, 3 or 5 free sessions, added after purchase. "
         "Christmas hours: from 24 December 2026 to 1 January 2027 the clinic is open to members only, by appointment. "
         "We will do our very best to accommodate members, however spaces are limited. "
         "Treatments are for over-18s only. T&amp;Cs apply.")

r = stripes_top()
HERO_ALT = ("Merry Christmas from all of us at LIVBETTER, with twinkling string lights. Thank you for every session, every coffee and every hello this year. "
            "We hope your Christmas is restful, warm and full of the people you love. Meet you in the new year.")
r += band(MOSS, img(U, "1_hero_dk.gif", HERO_ALT)).replace("<tr>", '<tr class="dk">', 1)
r += band(MOSS, img(U, "1_hero.gif", HERO_ALT)).replace("<tr>", '<tr class="mb" style="display:none;mso-hide:all;">', 1)
_unused = band(MOSS, img(U, "1_hero.gif",
    "Merry Christmas from all of us at LIVBETTER, with twinkling string lights. Thank you for every session, every coffee and every hello this year. We hope your Christmas is restful, warm and full of the people you love. Meet you in the new year."))
r += tear(T, "t2_mp.png", PAPER)
r += band(PAPER, img(U, "1b_note.jpg", "A photo of Patrick and Olivia, founders of LIVBETTER. A note from us: This year has been one to remember, and that's because of you. Thank you for trusting us with your time and your wellbeing. Have a restful Christmas with the people you love, and we'll meet you in the new year. Patrick and Olivia."))
r += band(PAPER, img(U, "2_hbot.jpg",
    "Last three days: start with HBOT. Buy a pack by Thursday 24 December and we add the free sessions after you buy. Buy 5, get 1 free, £450. Buy 10, get 3 free, £805. Buy 20, get 5 free, £1,500.", HP))
r += button(PAPER, "Choose your pack", HP, "4px 20px 44px")
r += tear(T, "t2_pm.png", MOSS)
r += band(MOSS, img(U, "3_hours.jpg",
    "Christmas hours. Monday 21 to Wednesday 23 December, open as usual. Thursday 24 December to Friday 1 January, members only, by appointment. Saturday 2 January, open to everyone again. Members, message us on WhatsApp or email hello@livbetter.uk to book a session over the holidays.", WA))
r += button(MOSS, "Members: book on WhatsApp", WA, "4px 20px 44px")
r += footer(F, "moss", TERMS)

html = page("Merry Christmas from LIVBETTER", "Last three days for free HBOT sessions, and our Christmas hours.", r)
html = html.replace("@media (max-width:620px){", "@media (max-width:620px){.dk{display:none!important;} .mb{display:table-row!important;} ", 1)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
open(OUT, "w").write(html)
print("wrote", OUT)
