import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
OUT = sys.argv[3] if len(sys.argv) > 3 else "email.html"
TEARS = sys.argv[4] if len(sys.argv) > 4 else "../2026-12-01-gift-of-feeling-better/"

HP = "https://www.joinlivbetter.com/hbot-packs"
GC = "https://www.joinlivbetter.com/gift-cards"
BOOK = "https://momence.com/appointments/43664?boardId=276215"
HBOT = "https://momence.com/appointments/43664?boardId=181696"
ACU = "https://momence.com/appointments/43664?boardId=178856"
INK = "#1B1F14"; BODY = "#4A4E40"

TERMS = ("HBOT packs: offer runs until 24 December 2026. Buy a pack of 5, 10 or 20 sessions and get 1, 3 or 5 free sessions, added after purchase. "
         "Gift cards can be used on any LIVBETTER treatment and are sent by email. They cannot be used with independent practitioners. "
         "Acupuncture: 10% off with Dr Ruzeen applies to appointments in December 2026. "
         "Research quoted: Hachmo et al., Aging, 2020; Laukkanen et al., JAMA Internal Medicine, 2015 (traditional sauna); "
         "Zhao et al., Journal of Athletic Training, 2012; Wunsch &amp; Matuschka, Photomedicine and Laser Surgery, 2014. "
         "Results vary from person to person. Treatments are for over-18s only. T&amp;Cs apply.")

def dk(row): return row.replace("<tr>", '<tr class="dk">', 1)
def mb(row): return row.replace("<tr>", '<tr class="mb" style="display:none;mso-hide:all;">', 1)

A = {
 "hero": "Three numbers worth knowing. The science of feeling better: what the research found about hyperbaric oxygen, sauna and red light.",
 "1": "Hyperbaric oxygen, 37% fewer senescent T cells. Younger at a cellular level: after 60 HBOT sessions, healthy adults over 64 had longer telomeres (up to 38%) and 37% fewer senescent T cells. Hachmo et al., 2020.",
 "2": "Sauna, 40% lower risk of death. A 20-year habit worth having: Finnish men who used a sauna 4 to 7 times a week had a 40% lower risk of death from any cause, and 63% lower risk of sudden cardiac death, than once-a-week users. Laukkanen et al., 2015.",
 "3": "Red light, 63% more melatonin. Sleep, recovery and skin: two weeks of nightly whole-body red light gave better sleep and 63% more melatonin than placebo (Zhao et al., 2012). After 30 sessions, experts rated wrinkles better in 69% of people (Wunsch and Matuschka, 2014).",
}
LINK = {"1": HBOT, "2": BOOK, "3": BOOK}

r = stripes_top()
r += band(MOSS, img(U, "s_top.jpg", "LIVBETTER, the research, 56 London End. The LB logo in a Christmas wreath."))
r += band(PAPER, img(U, "s_hero.jpg", A["hero"]))
for i in "123":
    r += dk(band(PAPER, img(U, f"r{i}.jpg", A[i], LINK[i])))
    r += mb(band(PAPER, img(U, f"m{i}.jpg", A[i], LINK[i])))
r += button(PAPER, "Book your first session", BOOK, "6px 20px 40px")
r += band(MOSS, img(U, "s_offer.jpg",
    "Until 24 December: start with HBOT. Buy a pack and we add the free sessions after you buy. Buy 5, get 1 free, £450. Buy 10, get 3 free, £805. Buy 20, get 5 free, £1,500.", HP))
r += button(MOSS, "Choose your pack", HP, "0 20px 44px")
r += band(PAPER, img(U, "8_giftcard.gif", "A LIVBETTER digital gift card, from £30, sent in minutes, sparkling.", GC), "26px 0 0")
r += band(PAPER, img(U, "s_gift.jpg",
    "Still shopping? There's still time. Digital gift cards from £30, any amount, sent by email in minutes. Gift ideas: HBOT DUO for two, the sauna suite for two, or The Discovery, £129, for someone new.", GC))
r += button(PAPER, "Buy a gift card", GC, "6px 20px 30px")
CAFE_MENU = "https://www.joinlivbetter.com/cafe#cafe-menu"
def item(name, note):
    return (f'<span style="display:block;padding-top:16px;font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-size:22px;line-height:28px;text-transform:uppercase;letter-spacing:1px;color:#F4F1E9;">{name}</span>'
            f'<span style="display:block;font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-style:italic;font-size:17px;line-height:24px;color:#B9C0A6;padding-top:4px;">{note}</span>')
r += tear(TEARS, "t2_pm.png", MOSS)
r += text(MOSS,
    f'<span style="display:block;font-family:{SANS};font-size:11px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#DAF24B;">The LIV Caf&eacute; &middot; This week</span>'
    f'<span style="display:block;font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-size:38px;line-height:44px;text-transform:uppercase;color:#F4F1E9;padding-top:14px;">What&rsquo;s on the menu</span>'
    + item("GF chocolate banana muffins", "Gluten-free, fresh from the counter")
    + item("GF energy balls", "Gluten-free, a small something before or after your session")
    + item("Wholemeal couscous salad", "With roasted veg and tahini yoghurt"),
    "padding:40px 36px 26px;")
r += band(MOSS, img(U, "7_salad.jpg", "Wholemeal couscous salad with roasted veg and tahini yoghurt, on a cream plate at The LIV Café.", CAFE_MENU), "0 36px 8px")
r += button(MOSS, "See the full menu", CAFE_MENU, "8px 20px 40px")
r += tear(TEARS, "t2_mp.png", PAPER)
r += text(PAPER,
    f'<span style="display:block;border-top:1px solid #CFC9BA;padding-top:0;border-top:0;font-family:{SANS};font-size:11px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#6B7A2A;">Also in December</span>'
    f'<span style="display:block;font-family:{SANS};font-size:16px;line-height:26px;color:{BODY};padding-top:10px;">'
    f'<b style="color:{INK};">10% off acupuncture with Dr Ruzeen</b>, all month. '
    f'<a href="{ACU}" target="_blank" style="color:{INK};text-decoration:underline;">Book acupuncture</a></span>',
    "padding:34px 40px 36px;")
r += footer(F, "paper", TERMS)

html = page("The science of feeling better",
            "Three numbers worth knowing, HBOT packs with free sessions until 24 December, and this week at The LIV Café.", r)
html = html.replace("@media (max-width:620px){", "@media (max-width:620px){.dk{display:none!important;} .mb{display:table-row!important;} ", 1)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
open(OUT, "w").write(html)
print("wrote", OUT)
