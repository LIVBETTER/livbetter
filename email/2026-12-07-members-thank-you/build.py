import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

# U = images for this email, F = footer folder, T = folder holding the tear tiles
U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
T = sys.argv[3] if len(sys.argv) > 3 else "../2026-12-01-gift-of-feeling-better/"
OUT = sys.argv[4] if len(sys.argv) > 4 else "email.html"

WA = "https://wa.me/447517271951?text=Hi%20LIVBETTER%2C%20I%27d%20like%20to%20book%20my%20members%27%20red%20light%20session"
INK = "#1B1F14"; BODY = "#4A4E40"
BOD = "'Bodoni Moda',Didot,Georgia,serif"

TERMS = ("One drink from The LIV Caf&eacute; menu and one full-body red light session per member, on us. "
         "For current LIVBETTER members, including each person on a shared membership. "
         "Use by Wednesday 23 December 2026 (we close from 24 December to 1 January). "
         "Red light sessions are subject to availability. Not exchangeable for cash and cannot be transferred.")

def step(n, title, body):
    return text(PAPER,
        f'<span style="display:block;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#6B7A2A;">{n}</span>'
        f'<span style="display:block;font-family:{BOD};font-size:30px;line-height:36px;color:{INK};padding-top:10px;">{title}</span>'
        f'<span style="display:block;font-family:{SANS};font-size:16px;line-height:26px;color:{BODY};padding-top:10px;">{body}</span>',
        "padding:0 40px 30px;")

r = stripes_top()
r += band(MOSS, img(U, "1_thanks.jpg",
    "For our members. Thank you so much for your business and for supporting us this year. Two things are on us: "
    "a drink at The LIV Café and a full-body red light session. Any time before we close for Christmas on Thursday 24 December."))
r += tear(T, "t2_mp.png", PAPER)
r += text(PAPER, "Hello {{contact.first_name}},",
    f"padding:34px 30px 6px;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;color:#5A5E4E;")
r += text(PAPER, "Here&#39;s how to claim them.",
    f"padding:6px 30px 34px;font-family:{BOD};font-style:italic;font-size:22px;line-height:30px;color:{INK};")
r += step("01 &middot; The LIV Caf&eacute;", "Your drink",
    "Any drink on the menu, including the Christmas specials. Just mention this email at the counter.")
r += step("02 &middot; Full-body red light", "Your session",
    "Book with the front desk next time you&#39;re in, or message us on WhatsApp on "
    f"<a href=\"{WA}\" target=\"_blank\" style=\"color:{INK};text-decoration:none;white-space:nowrap;\"><b>07517 271951</b></a>. "
    "Tell us it&#39;s your members&#39; session.")
r += button(PAPER, "Book your red light", WA, "0 20px 40px")
r += band(PAPER, img(U, "2_redlight.jpg", "The full-body red light bed at LIVBETTER, glowing red."))
r += text(PAPER,
    f'<span style="display:block;font-family:{BOD};font-style:italic;font-size:22px;line-height:32px;color:{INK};">'
    "Thank you for being part of LIVBETTER this year.<br>We can&#39;t wait to see you.</span>",
    "padding:36px 40px 4px;")
r += footer(F, "paper", TERMS)

html = page("Thank you, from all of us at LB",
            "A drink and a full-body red light session, on us, before Christmas.", r)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
open(OUT, "w").write(html)
print("wrote", OUT)
