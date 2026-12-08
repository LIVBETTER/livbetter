import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
OUT = sys.argv[3] if len(sys.argv) > 3 else "email.html"
T = sys.argv[4] if len(sys.argv) > 4 else "../2026-12-01-gift-of-feeling-better/"

MEM = "https://www.joinlivbetter.com/memberships"
JC = "https://www.joinlivbetter.com/juice-club"
TOUR = "https://momence.com/appointments/43664?boardId=143969"
INK = "#1B1F14"; BODY = "#4A4E40"
BOD = "'Bodoni Moda',Didot,Georgia,serif"

TERMS = ("Membership offer: for new members who join between 1 and 31 January 2027. Pay for your first three months and your fourth month is free. "
         "LIVResident can be shared between two people and LIVUltimate between up to three; prices per person assume the membership is shared. "
         "Juice Club: weekly subscription, cancel any time before the Saturday 8pm cut-off; boxes already locked are charged. "
         "Research quoted: Lally et al., European Journal of Social Psychology, 2010. Treatments are for over-18s only. T&amp;Cs apply.")

r = stripes_top()
HERO_PHOTO = "Sunlit HBOT chairs at LIVBETTER. New members, offer ends 31 January."
r += band(MOSS, img(U, "1a_top.jpg", "January only."))
r += (f'<tr class="dk"><td bgcolor="{MOSS}" style="background-color:{MOSS};font-size:0;line-height:0;">'
      f'<a href="{MEM}" target="_blank" style="text-decoration:none;"><img src="{U}1w_photo.jpg" width="600" alt="{HERO_PHOTO}" '
      f'style="display:block;width:100%;height:auto;border:0;outline:none;text-decoration:none;"></a></td></tr>\n')
r += band(MOSS, img(U, "1m_photo.jpg", HERO_PHOTO, MEM)).replace("<tr>", '<tr class="mb" style="display:none;mso-hide:all;">', 1)
r += band(MOSS, img(U, "1c_text.jpg",
    "New year, new you: your fourth month is free. Join LIVBETTER in January, pay for three months and we'll give you the fourth. 66 days to build a habit. 120 days with us, you pay for 90. Last day to join, 31 January.", MEM))
r += button(MOSS, "Start your membership", MEM, "6px 20px 40px")
r += tear(T, "t2_mp.png", PAPER)
r += band(PAPER, img(U, "2_membership.jpg",
    "Choose your membership. Pay three months, get four. LIVBase £225 a month, save £225. LIVResident £495 a month, share with 2 at £247.50 each, save £495. LIVUltimate £795 a month, share with up to 3 at £265 each, save £795. Your fourth month free on every membership. New members only, join by 31 January.", MEM))
r += button(PAPER, "Choose your membership", MEM, "30px 20px 14px")
r += text(PAPER, f'<span style="font-family:{SANS};font-size:14px;line-height:22px;color:{BODY};">Not sure which one? <a href="{TOUR}" target="_blank" style="color:{INK};text-decoration:underline;">Book a free tour first</a>.</span>',
          "padding:6px 30px 40px;")
r += tear(T, "t2_pm.png", MOSS)
r += band(MOSS, img(U, "3_juice.jpg",
    "Dry January? Start with the Juice Club. After the festive season, let us do the work. Cold-pressed juices, picked by you every week. 3 juices £24 a week, 5 juices £38, 7 juices £49. Pick by Saturday, delivered Monday within a mile of Beaconsfield, or collect from The LIV Café. Cancel any time.", JC))
r += button(MOSS, "Join the Juice Club", JC, "26px 20px 44px")
r += tear(T, "t2_mp.png", PAPER)
r += text(PAPER,
    f'<span style="display:block;font-family:{BOD};font-style:italic;font-size:20px;line-height:30px;color:{INK};">'
    "P.S. The offer ends on 31 January. Join this month and your fourth month is on us.</span>",
    "padding:36px 40px 6px;")
r += footer(F, "paper", TERMS)

html = page("New year, new you", "Your fourth month free when you join LIVBETTER in January. Plus the Juice Club for Dry January.", r)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
html = html.replace("@media (max-width:620px){", "@media (max-width:620px){.dk{display:none!important;} .mb{display:table-row!important;} ", 1)
open(OUT, "w").write(html)
print("wrote", OUT)
