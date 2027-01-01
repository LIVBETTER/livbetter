"""LIVBETTER full-width email builder. Every band's colour runs edge to edge; content stays in a 600px column."""
MOSS="#172507"; PAPER="#ECE9E2"; LIME="#DAF24B"
SANS="'Instrument Sans',Helvetica,Arial,sans-serif"
def band(bg,inner,pad="0"):
    return (f'<tr><td bgcolor="{bg}" align="center" style="background-color:{bg};padding:{pad};">'
            f'<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;"><tr><td style="font-size:0;line-height:0;">{inner}</td></tr></table></td></tr>\n')
def img(U,f,alt,link=None):
    i=f'<img src="{U}{f}" width="600" alt="{alt}" style="display:block;width:100%;max-width:600px;height:auto;border:0;outline:none;text-decoration:none;">'
    return f'<a href="{link}" target="_blank" style="text-decoration:none;">{i}</a>' if link else i
def stripes_top():
    rows=[(LIME,5),(MOSS,2),(LIME,1),(MOSS,2),(LIME,1),(MOSS,3)]
    return ''.join(f'<tr><td bgcolor="{c}" height="{h}" style="background-color:{c};height:{h}px;font-size:0;line-height:0;">&nbsp;</td></tr>\n' for c,h in rows)
def stripes_bottom():
    rows=[(PAPER,3),(LIME,1),(PAPER,2),(MOSS,1),(PAPER,1),(LIME,6)]
    return ''.join(f'<tr><td bgcolor="{c}" height="{h}" style="background-color:{c};height:{h}px;font-size:0;line-height:0;">&nbsp;</td></tr>\n' for c,h in rows)
def tear(U,f,fallback):
    url=U+f
    return (f'<tr><td background="{url}" bgcolor="{fallback}" height="26" style="background-color:{fallback};background-image:url(\'{url}\');background-repeat:repeat-x;background-position:center top;height:26px;font-size:0;line-height:0;">&nbsp;</td></tr>\n')
def text(bg,html,style):
    return f'<tr><td bgcolor="{bg}" align="center" style="background-color:{bg};"><table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;"><tr><td align="center" style="{style}">{html}</td></tr></table></td></tr>\n'
def button(bg,label,link,pad):
    b=(f'<table role="presentation" class="btn" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:0 auto;"><tr><td align="center" bgcolor="{LIME}" style="border-radius:999px;mso-padding-alt:9px 26px;">'
       f'<a href="{link}" target="_blank" style="display:inline-block;padding:10px 26px;font-family:{SANS};font-size:12px;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;color:#152305;text-decoration:none;border-radius:999px;">{label}</a></td></tr></table>')
    return text(bg,b,f"padding:{pad};")
def page(title,preheader,rows,first_bg=MOSS):
    return f'''<!DOCTYPE html>
<html lang="en-GB"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="x-apple-disable-message-reformatting">
<title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&family=Bodoni+Moda:ital,opsz@1,6..96&display=swap" rel="stylesheet">
<style>body{{margin:0;padding:0;background:{PAPER};}} a{{color:inherit;}} @media (max-width:620px){{.wrap{{width:100%!important;}} .btn a{{padding:10px 20px!important;font-size:11px!important;letter-spacing:2px!important;}}}}</style>
</head>
<body style="margin:0;padding:0;background:{PAPER};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{preheader}&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;">
{rows}</table>
</body></html>
'''

# ---- Standard LIVBETTER footer (same on every email; only the background changes) ----
# bg: "paper" | "moss" | "espresso". F = base URL of the email/footer/ folder (raw GitHub at a commit).
FOOT_BG={"paper":("#ECE9E2","#5A5E4E","#3F4335","#1B1F14","signoff_paper.png"),
         "moss":("#172507","#B9C0A6","#F4F1E9","#F4F1E9","signoff_moss.png"),
         "espresso":("#2B1D18","#D9CDBD","#F4F1E9","#F4F1E9","signoff_espresso.png")}
def footer(F,bg="paper",terms=None):
    c,muted,link,strong,so=FOOT_BG[bg]
    fs="font-family:'Instrument Sans',Helvetica,Arial,sans-serif;"
    r=band(c,f'<img src="{F}{so}" width="600" alt="Meet you at LB." style="display:block;width:100%;max-width:600px;height:auto;border:0;outline:none;text-decoration:none;">')
    addr=(f'<span style="display:block;padding:4px 0 18px;font-size:11px;line-height:20px;letter-spacing:2px;text-transform:uppercase;color:{muted};">LIVBETTER &middot; <a href="https://maps.google.com/?q=LIVBETTER+56+London+End+Beaconsfield+HP9+2JH" target="_blank" style="color:{muted};text-decoration:none;"><span style="white-space:nowrap;">56 London End</span> &middot; <span style="white-space:nowrap;">Beaconsfield HP9 2JH</span></a><br>'
          f'<a href="https://www.joinlivbetter.com" target="_blank" style="color:{link};text-decoration:none;">joinlivbetter.com</a> &nbsp;&middot;&nbsp; <a href="https://www.instagram.com/livbetter.uk/" target="_blank" style="color:{link};text-decoration:none;">@livbetter.uk</a> &nbsp;&middot;&nbsp; <a href="https://www.instagram.com/thelivcafe/" target="_blank" style="color:{link};text-decoration:none;">@thelivcafe</a></span>')
    t=(f'<span style="display:block;padding:6px 6px 18px;font-size:11px;line-height:17px;color:{muted};">{terms}</span>' if terms else '')
    u=f'<span style="display:block;font-size:12px;line-height:20px;color:{muted};">No longer want these emails? <a href="{{{{email.unsubscribe_link}}}}" target="_blank" style="color:{strong};text-decoration:underline;">Unsubscribe</a></span>'
    r+=text(c,addr+t+u,f"padding:0 30px 30px;{fs}")
    r+="".join(f'<tr><td bgcolor="{x}" height="{h}" style="background-color:{x};height:{h}px;font-size:0;line-height:0;">&nbsp;</td></tr>\n' for x,h in [(MOSS,3),(LIME,1),(MOSS,2),(LIME,1),(MOSS,2),(LIME,5)])
    r+=text(MOSS,"&copy; 2027 LIVBETTER Limited",f"padding:22px 30px;{fs}font-size:13px;line-height:20px;color:#F4F1E9;")
    return r
