import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
OUT = sys.argv[3] if len(sys.argv) > 3 else "email.html"
T = sys.argv[4] if len(sys.argv) > 4 else "../2026-12-01-gift-of-feeling-better/"
MEMBERS = len(sys.argv) > 5 and sys.argv[5] == "members"

MEM = "https://www.joinlivbetter.com/memberships"
JC = "https://www.joinlivbetter.com/juice-club"
TOUR = "https://momence.com/appointments/43664?boardId=143969"
HBOT = "https://www.joinlivbetter.com/hbot-packs"
GX = "https://www.joinlivbetter.com"
FORM = "https://client.agdashboard.com/widget/form/Rolxxvtx4gnwNrHmkwWB"
INK = "#1B1F14"; BODY = "#4A4E40"
BOD = "'Bodoni Moda',Didot,Georgia,serif"

TERMS = ("New Year offer: £50 off the first monthly payment of a LIVBase, LIVResident or LIVUltimate monthly membership with code NEWYEAR50, for new members who join by 31 January 2027. One use per person; not valid on annual memberships; cannot be combined with other offers. "
         "Full Body MOT: included with every LIVBETTER membership, provided by GX Physio &amp; Performance; new members book within three months of joining, existing members by 31 March 2027. "
         "Juice Club: weekly subscription, cancel any time. Tell us by Saturday and we refund that week's box. "
         "Research quoted: Hadanny et al., Aging, 2020; Hachmo et al., Aging, 2020. Results come from specific groups of people and may not apply to everyone. "
         "Treatments are for over-18s only. T&amp;Cs apply.")
CAFE = "https://www.joinlivbetter.com/cafe#cafe-menu"
COFFEE = "https://signup.perkstar.co.uk/getpass/8233966"

r = stripes_top()
if MEMBERS:
    r += band(MOSS, img(U, "1_hero_members.jpg",
        "Happy new year from LIVBETTER. New year, new you: your health matters. Feel your best, every day. Thank you for starting 2027 with us. Here's what's new at LIVBETTER this January."))
    r += text(MOSS, "&nbsp;", "padding:0 0 30px;")
else:
    r += band(MOSS, img(U, "1_hero.jpg",
        "Happy new year from LIVBETTER. New year, new you: your health matters. Feel your best, every day. Join LIVBETTER this January and take £50 off your first month of any membership.", MEM))
    r += band(MOSS, img(U, "1b_envelope.gif",
        "Use code NEWYEAR50 at sign-up for £50 off your first month of any membership.", MEM))
    r += text(MOSS, f'<span style="font-family:{SANS};font-size:14px;line-height:22px;color:#F4F1E9;">Your code: <b style="color:#DAF24B;letter-spacing:2px;">NEWYEAR50</b></span>', "padding:18px 30px 4px;")
    r += button(MOSS, "Start your membership", MEM, "6px 20px 40px")
r += band(PAPER, img(U, "4_forty.jpg",
    "Hyperbaric oxygen, The Forty. It builds over a course. Forty 90-minute sessions, five a week for eight weeks, at the session frequency used in published research, with check-ins at sessions 5, 10, 20 and 40. Sharper attention and processing speed: Hadanny et al., Aging, 2020. Longer telomeres, fewer senescent cells: Hachmo et al., Aging, 2020. Our clients come for all sorts of reasons: recovering after training, sleeping better, steadier energy, clearer focus, healthier-looking skin, or simply feeling their best. It's also chosen by clients preparing for and recovering after surgery. Ours is the only chamber approved by BAPS. The Forty £3,995, under £100 a session.", HBOT))
r += button(PAPER, "Start The Forty", HBOT, "26px 20px 44px")
r += band(MOSS, img(U, "3_juice.jpg",
    "Dry January? Start with the Juice Club. Cold-pressed juices, picked by you every week. Cancel any time, no contract. Away this week? Tell us by Saturday and we refund that week. 3 juices £24 a week, 5 juices £38, 7 juices £49.", JC))
r += button(MOSS, "Join the Juice Club", JC, "26px 20px 44px")
r += band(MOSS, img(U, "5_coffee.jpg",
    "Live or work in Old Town Beaconsfield? Your coffee, every weekday, for £30 a month. Organic coffee and organic milk, no syrups, no additives. Also at the counter: fresh salads and energy bites every week.", COFFEE))
r += button(MOSS, "Join the Coffee Subscription", COFFEE, "26px 20px 14px")
r += text(MOSS, f'<span style="font-family:{SANS};font-size:14px;line-height:22px;color:#F4F1E9;">See what&rsquo;s on this week: <a href="{CAFE}" target="_blank" style="color:#DAF24B;text-decoration:underline;">the caf&eacute; menu</a>.</span>',
          "padding:6px 30px 44px;")
r += band(PAPER, img(U, "6_gx_members.jpg" if MEMBERS else "6_gx.jpg",
    "New at LIVBETTER: GX Physio and Performance. Physiotherapy, shockwave, injection therapy and more. Members only: a free Full Body MOT, included with every membership. Coming soon: the LIVBETTER Run Club, a weekly run led by GX Physio and Performance. Join the list to hear the start date.", FORM))
r += button(PAPER, "Join the Run Club list", FORM, "20px 20px 14px")
r += text(PAPER,
    f'<span style="display:block;font-family:{BOD};font-style:italic;font-size:20px;line-height:30px;color:{INK};">' +
    ("P.S. Your free Full Body MOT with GX Physio &amp; Performance is ready to book, any time before the end of March." if MEMBERS else "P.S. Your £50 off ends on 31 January. Use code NEWYEAR50 when you join any membership.") + "</span>",
    "padding:30px 40px 6px;")
if MEMBERS:
    TERMS = TERMS.split("Full Body MOT:",1)[1]
    TERMS = "Full Body MOT:" + TERMS
r += footer(F, "paper", TERMS)

html = page("New year, new you", "The Forty, the Juice Club for Dry January, our new coffee subscription and GX Physio & Performance." if MEMBERS else "£50 off your first month of any membership, The Forty, the Juice Club for Dry January and GX Physio & Performance.", r)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
open(OUT, "w").write(html)
print("wrote", OUT)
