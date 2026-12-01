import sys
from fullwidth import *
U=sys.argv[1] if len(sys.argv)>1 else "https://raw.githubusercontent.com/LIVBETTER/livbetter/NEWSHA/email/2026-12-01-gift-of-feeling-better/"
GC="https://www.joinlivbetter.com/gift-cards"; HP="https://www.joinlivbetter.com/hbot-packs"; MEM="https://www.joinlivbetter.com/memberships"

def torn_photo(U,bg,tearf,f,alt,link=None):
    u=U+tearf
    return (f'<tr><td align="center" bgcolor="{bg}" background="{u}" style="background-color:{bg};background-image:url(\'{u}\');background-repeat:repeat-x;background-position:center top;">'
            f'<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;"><tr><td style="font-size:0;line-height:0;">{img(U,f,alt,link)}</td></tr></table></td></tr>\n')

def wide_photo(U,bg,f,alt,link=None):
    i=f'<img src="{U}{f}" width="600" alt="{alt}" style="display:block;width:100%;height:auto;border:0;outline:none;text-decoration:none;">'
    if link: i=f'<a href="{link}" target="_blank" style="text-decoration:none;">{i}</a>'
    return f'<tr class="dk"><td bgcolor="{bg}" align="center" style="background-color:{bg};font-size:0;line-height:0;">{i}</td></tr>\n'
def mob_only(row):
    return row.replace('<tr>','<tr class="mb" style="display:none;mso-hide:all;">',1)
TERMS="HBOT packs: offer runs from 1 to 24 December 2026. Buy a pack of 5, 10 or 20 sessions by 24 December and get 1, 3 or 5 free sessions, added after purchase. Gift cards can be used on any LIVBETTER treatment and are sent by email. They cannot be used with the independent practitioners who work at the clinic, such as physiotherapy and other therapists. Membership offer: new LIVBase, LIVResident and LIVUltimate memberships bought in December 2026 pay for December 2026, January and February 2027, and get March 2027 free. LIVResident can be shared between two people; LIVUltimate by up to three people in one household. Regenerative aesthetics: 20% off applies to treatments booked by 31 December 2026; a consultation is needed before any treatment. Research quoted: Hachmo et al., Aging, 2020; Zilberman-Itskovich et al., Scientific Reports, 2022; Hadanny et al., Aging, 2020. Treatments are for over-18s only. T&amp;Cs apply."
r=stripes_top()
r+=band(MOSS,img(U,"1_masthead.jpg","Give the gift of feeling better. LIVBETTER gift cards from £30, any amount, any treatment: HBOT, red light, sauna and more. Sent by email in minutes.",GC))
r+=band(MOSS,img(U,"1b_tree.gif","A Christmas tree drawn in cream line, its lights twinkling in lime and gold, with a lime star on top.",GC))
r+=button(MOSS,"Buy a gift card",GC,"14px 20px 40px")
r+=tear(U,"t2_mp.png",PAPER)
r+=text(PAPER,"Hello {{contact.first_name}},",f"padding:30px 30px 0;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;color:#5A5E4E;")
r+=band(PAPER,img(U,"2_membership.jpg","No. 01, new members, join in December: four months, pay for three. For you, or as a gift. Join in December, pay for December, January and February, and March is on us. LIVBase £225 a month, 20 credits. LIVResident £495 a month, 40 credits, share it between two people. LIVUltimate £795 a month, 80 credits, share with up to three people at home.",MEM))
r+=text(PAPER,"""Use your credits across <b style="color:#1B1F14">hard-shell HBOT, full-body red light, sauna, PEMF and compression</b>. Every membership can be bought on its own. <b style="color:#1B1F14">LIVResident can be shared between two people</b>, and <b style="color:#1B1F14">LIVUltimate with up to three people at home</b>.""",f"padding:4px 36px 22px;font-family:{SANS};font-size:16px;line-height:26px;color:#4A4E40;")
r+=button(PAPER,"Choose a membership",MEM,"6px 20px 44px")
r+=(wide_photo(U,MOSS,"3w_hbot_photo.jpg","No. 02, the gift of HBOT, until 24 December: more time in the chamber. Give a pack of 60-minute sessions this December, and we add the free ones after you buy. Buy 5, get 1 free, £450. Buy 10, get 3 free, £805. Buy 20, get 5 free, £1,500. The only HBOT chamber approved by BAPS.",GC)).replace("<tr","<tr data-grp=\"#ECE9E2\"",1)
r+=(mob_only(torn_photo(U,MOSS,"t2_pm.png","3m_hbot_photo.jpg","No. 02, the gift of HBOT, until 24 December: more time in the chamber. Give a pack of 60-minute sessions this December, and we add the free ones after you buy. Buy 5, get 1 free, £450. Buy 10, get 3 free, £805. Buy 20, get 5 free, £1,500. The only HBOT chamber approved by BAPS.",GC))).replace("<tr","<tr data-grp=\"#ECE9E2\"",1)
r+=band(MOSS,img(U,"3c_hbot.jpg","No. 02, the gift of HBOT, until 24 December: more time in the chamber. Give a pack of 60-minute sessions this December, and we add the free ones after you buy. Buy 5, get 1 free, £450. Buy 10, get 3 free, £805. Buy 20, get 5 free, £1,500. The only HBOT chamber approved by BAPS.",GC))
r+=text(MOSS,'<span style="display:block;border-top:1px solid #3A4A26;padding-top:28px;font-size:11px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#DAF24B;">What the research found</span><span style="display:block;font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-size:40px;line-height:46px;color:#F4F1E9;padding-top:14px;">38% &amp; 37%</span><span style="display:block;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#B9BCAE;padding-top:6px;">longer telomeres &middot; fewer senescent cells</span>',f"padding:6px 36px 6px;font-family:{SANS};")
r+=text(MOSS,"""<span style="display:block;font-size:11px;line-height:16px;letter-spacing:3px;text-transform:uppercase;font-weight:600;color:#DAF24B;padding-bottom:8px;">Ageing</span>Telomeres are the protective caps on your chromosomes, and they shorten as we age. Senescent cells are worn-out cells that stop dividing and build up with age. <b style="color:#F4F1E9">Scientists use both as markers of biological age.</b> In a 2020 study, 35 adults over 64 had sixty sessions over ninety days. Their telomeres grew by over 20%, and by up to 38% in some immune cells, while senescent cells fell by up to 37%.""",f"padding:8px 36px 0;font-family:{SANS};font-size:16px;line-height:26px;color:#D9D6CC;")
r+=text(MOSS,"""<span style="display:block;font-size:11px;line-height:16px;letter-spacing:3px;text-transform:uppercase;font-weight:600;color:#DAF24B;padding-bottom:8px;">Fatigue, brain fog, energy and sleep</span>In a 2022 trial, 73 adults with long COVID had forty sessions or a placebo. The HBOT group reported <b style="color:#F4F1E9">more energy and better sleep</b>, and scored better on <b style="color:#F4F1E9">attention and thinking</b> tests. A separate trial of 63 adults over 64 found sharper attention and more blood flow to the brain.""",f"padding:26px 36px 0;font-family:{SANS};font-size:16px;line-height:26px;color:#D9D6CC;")
r+=text(MOSS,"""<span style="display:block;font-size:11px;line-height:16px;letter-spacing:3px;text-transform:uppercase;font-weight:600;color:#DAF24B;padding-bottom:8px;">Before and after surgery</span>Plastic surgeons use HBOT around some procedures, and ours is <b style="color:#F4F1E9">the only chamber approved by BAPS</b>. Check with your surgeon first.""",f"padding:26px 36px 0;font-family:{SANS};font-size:16px;line-height:26px;color:#D9D6CC;")
r+=text(MOSS,"Hachmo et al., Aging, 2020 &middot; Zilberman-Itskovich et al., Scientific Reports, 2022 &middot; Hadanny et al., Aging, 2020. The studies used 90-minute sessions at 2 ATA.",f"padding:18px 36px 26px;font-family:{SANS};font-size:12px;line-height:18px;color:#9A9C8E;")
r+=button(MOSS,"Give HBOT",HP,"0 20px 44px")
AES="https://momence.com/appointments/43664?boardId=181696"
r+=wide_photo(U,PAPER,"4w_aes_photo.jpg","No. 03, regenerative aesthetics with Aneesa: the winter skin reset. Next clinic day: Monday 7 December, 10am to 2pm. Microneedling, exosomes, skin boosters and polynucleotides. A free skin consultation and plan, and 20% off any treatment until 31 December.",AES)
r+=mob_only(torn_photo(U,PAPER,"t2_mp.png","4m_aes_photo.jpg","No. 03, regenerative aesthetics with Aneesa: the winter skin reset. Next clinic day: Monday 7 December, 10am to 2pm. Microneedling, exosomes, skin boosters and polynucleotides. A free skin consultation and plan, and 20% off any treatment until 31 December.",AES))
r+=band(PAPER,img(U,"4c_aes.jpg","No. 03, regenerative aesthetics with Aneesa: the winter skin reset. Next clinic day: Monday 7 December, 10am to 2pm. Microneedling, exosomes, skin boosters and polynucleotides. A free skin consultation and plan, and 20% off any treatment until 31 December.",AES))
r+=text(PAPER,"""Not sure what to book? <b style="color:#1B1F14">Start with a free consultation</b> and leave with a plan made for your skin.""",f"padding:4px 36px 22px;font-family:{SANS};font-size:16px;line-height:26px;color:#4A4E40;")
r+=button(PAPER,"Book your free consultation",AES,"6px 20px 44px")
r+=(wide_photo(U,"#2B1D18","5w_cafe_photo.jpg","Gingerbread latte, gingerbread matcha and festive protein shake")).replace("<tr","<tr data-grp=\"#ECE9E2\"",1)
r+=(mob_only(torn_photo(U,"#2B1D18","t2_pe.png","5_cafe.jpg","No. 04, the LIV Café, limited time: holiday drinks. Gingerbread latte, gingerbread matcha and a festive protein shake, on the bar for a limited time. At the LIV Café, 56 London End. Open to everyone."))).replace("<tr","<tr data-grp=\"#ECE9E2\"",1)
r+='<tr class="dk"><td bgcolor="#2B1D18" align="center" style="background-color:#2B1D18;"><table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;"><tr><td style="font-size:0;line-height:0;">'+img(U,"5c_cafe.jpg","No. 04, the LIV Café, limited time: holiday drinks. Gingerbread latte, gingerbread matcha and a festive protein shake, on the bar for a limited time. At the LIV Café, 56 London End. Open to everyone.")+'</td></tr></table></td></tr>\n'
r+=text("#2B1D18","""Plus <b style="color:#F4F1E9">fresh food made daily</b>, baked goods, smoothies, cold-pressed juice, matcha and coffee on the full menu.""",f"padding:0 40px 22px;font-family:{SANS};font-size:16px;line-height:26px;color:#D9CDBD;")
r+=button("#2B1D18","See the food and full menu","https://www.joinlivbetter.com/cafe#cafe-menu","0 20px 44px")
r+=tear(U,"t2_ep.png",PAPER)
r+=text(PAPER,"Christmas hours",f"padding:30px 30px 0;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;font-weight:600;color:#5A5E4E;")
r+=text(PAPER,'<span style="display:inline-block;border:1px solid #C9C4B6;padding:18px 26px;"><span style="font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-size:22px;line-height:30px;color:#1B1F14;">Closed Thursday 24 December<br>to Friday 1 January</span><br><span style="font-family:\'Bodoni Moda\',Didot,Georgia,serif;font-style:italic;font-size:18px;line-height:28px;color:#4A4E40;">We reopen on Saturday 2 January.</span></span>',"padding:14px 30px 0;")
r+=text(PAPER,'Need to see us while we&#39;re closed? <b style="color:#1B1F14">Ask about a personal appointment</b> at <a href="mailto:hello@livbetter.uk" style="color:#1B1F14;">hello@livbetter.uk</a> or on <a href="tel:+441494313616" style="color:#1B1F14;text-decoration:none;">01494 313616</a>.',f"padding:16px 40px 0;font-family:{SANS};font-size:16px;line-height:26px;color:#4A4E40;")
r+=band(PAPER,img(U,"6_merry_christmas_dk.jpg","Merry Christmas from all of us at LIVBETTER, between two wreaths."),"24px 0 0").replace("<tr>",'<tr class="dk">',1)
r+=mob_only(band(PAPER,img(U,"6_merry_christmas.jpg","Merry Christmas from all of us at LIVBETTER, between two wreaths."),"24px 0 0"))
F=sys.argv[2] if len(sys.argv)>2 else U.replace("2026-12-01-gift-of-feeling-better/","footer/")
r+=footer(F,"paper",TERMS)

def merge_runs(rows):
    import re as _re
    parts=[x for x in _re.split(r'(?m)^(?=<tr)', rows) if x.strip()]
    out=[];run=[];cur=None
    def flush():
        global_out=None
        if not run: return
        if len(run)==1: out.append(run[0])
        else: out.append(f'<tr><td bgcolor="{cur}" style="background-color:{cur};padding:0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{cur}" style="width:100%;background-color:{cur};">\n'+''.join(run)+'</table></td></tr>\n')
    for x in parts:
        m=_re.search(r'data-grp="([^"]+)"',x) or _re.search(r'bgcolor="([^"]+)"',x); bg=m.group(1).upper() if m else None
        if bg!=cur: flush(); run=[]; cur=bg
        run.append(x)
    flush()
    return ''.join(out)
r=merge_runs(r)
html=page("Give the gift of feeling better","Christmas gift cards from £30, the gift of HBOT, four months of membership for the price of three, and a free skin consultation on 7 December.",r)
# DKMQ
html=html.replace("@media (max-width:620px){","@media (max-width:620px){.dk{display:none!important;} .mb{display:table-row!important;} ",1)
html=html.replace("body{margin:0;padding:0;background:#ECE9E2;}","body{margin:0;padding:0;background:#172507;}").replace('<body style="margin:0;padding:0;background:#ECE9E2;">','<body style="margin:0;padding:0;background:#172507;">')
open("gift_email.html","w").write(html)
