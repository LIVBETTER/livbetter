import sys
sys.path.insert(0, "/home/claude/livbetter/email/_studio")
from fullwidth import *

# U = images for this email, F = footer folder, T = folder holding the tear tiles
U = sys.argv[1] if len(sys.argv) > 1 else ""
F = sys.argv[2] if len(sys.argv) > 2 else "../footer/"
T = sys.argv[3] if len(sys.argv) > 3 else "../2026-12-01-gift-of-feeling-better/"
OUT = sys.argv[4] if len(sys.argv) > 4 else "email.html"

WA = "https://wa.me/447517271951"
BOOK = "https://momence.com/appointments/43664?boardId=276215"
CODE = "MEMBERS2026"
INK = "#1B1F14"; BODY = "#4A4E40"
BOD = "'Bodoni Moda',Didot,Georgia,serif"

TERMS = ("One drink from The LIV Caf&eacute; menu and one full-body red light session per member, on us. "
         "For current LIVBETTER members, including each person on a shared membership. "
         "Use by Wednesday 23 December 2026 (we close from 24 December to 1 January). "
         "Code MEMBERS2026 gives one free full-body red light session per member. Sessions are subject to availability. Not exchangeable for cash and cannot be transferred.")

def step(n, title, body):
    return text(PAPER,
        f'<span style="display:block;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#6B7A2A;">{n}</span>'
        f'<span style="display:block;font-family:{BOD};font-size:30px;line-height:36px;color:{INK};padding-top:10px;">{title}</span>'
        f'<span style="display:block;font-family:{SANS};font-size:16px;line-height:26px;color:{BODY};padding-top:10px;">{body}</span>',
        "padding:0 40px 30px;")

r = stripes_top()
r += band(MOSS, img(U, "1_thanks.jpg",
    "To every LIVBETTER member. Thank you so much for being a LIVBETTER member, and for supporting us this year. As a member, two things are on us: "
    "a drink at The LIV Café and a full-body red light session. Any time before we close for Christmas on Thursday 24 December."))
r += tear(T, "t2_mp.png", PAPER)
r += text(PAPER, "Hello {{contact.first_name}},",
    f"padding:34px 30px 6px;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;color:#5A5E4E;")
r += text(PAPER, "Here&#39;s how to claim your member gifts.",
    f"padding:6px 30px 34px;font-family:{BOD};font-style:italic;font-size:22px;line-height:30px;color:{INK};")
r += step("01 &middot; The LIV Caf&eacute;", "Your drink",
    "Any drink on the menu, including the Christmas specials. Just mention this email at the counter.")
r += step("02 &middot; Full-body red light", "Your session",
    "Book online and enter this code at checkout. Or book with the front desk, or on WhatsApp on "
    f"<a href=\"{WA}\" target=\"_blank\" style=\"color:{INK};text-decoration:none;white-space:nowrap;\"><b>07517 271951</b></a>.")
r += text(PAPER,
    f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:0 auto;"><tr><td style="border:1px solid #1B1F14;padding:4px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td style="border:1px solid #9A9C8E;padding:14px 30px;text-align:center;">'
    f'<span style="display:block;font-family:{SANS};font-size:10px;line-height:14px;letter-spacing:4px;text-transform:uppercase;color:#5A5E4E;">Your code</span>'
    f'<span style="display:block;font-family:{BOD};font-size:30px;line-height:38px;letter-spacing:3px;color:{INK};padding-top:4px;">{CODE}</span>'
    '</td></tr></table></td></tr></table>',
    "padding:0 30px 28px;")
r += button(PAPER, "Book your red light", BOOK, "0 20px 40px")
ALT="The full-body red light bed at LIVBETTER, glowing red."
r += f'<tr class="dk"><td bgcolor="{PAPER}" align="center" style="background-color:{PAPER};font-size:0;line-height:0;"><a href="{BOOK}" target="_blank"><img src="{U}2w_redlight.jpg" width="600" alt="{ALT}" style="display:block;width:100%;height:auto;border:0;"></a></td></tr>\n'
r += band(PAPER, img(U, "2_redlight.jpg", ALT, BOOK)).replace("<tr>", '<tr class="mb" style="display:none;mso-hide:all;">', 1)
r += text(PAPER,
    f'<span style="display:block;font-family:{BOD};font-style:italic;font-size:22px;line-height:32px;color:{INK};">'
    "Thank you for being a LIVBETTER member this year.<br>We can&#39;t wait to see you.</span>",
    "padding:36px 40px 4px;")
r += footer(F, "paper", TERMS)

html = page("Thank you, from all of us at LB",
            "For our members: a drink and a full-body red light session, on us, before Christmas.", r)
html = html.replace("@media (max-width:620px){", "@media (max-width:620px){.dk{display:none!important;} .mb{display:table-row!important;} ", 1)
html = html.replace("body{margin:0;padding:0;background:#ECE9E2;}", "body{margin:0;padding:0;background:#172507;}") \
           .replace('<body style="margin:0;padding:0;background:#ECE9E2;">', '<body style="margin:0;padding:0;background:#172507;">')
open(OUT, "w").write(html)
print("wrote", OUT)
