import sys
from fullwidth import *
U=sys.argv[1] if len(sys.argv)>1 else "https://raw.githubusercontent.com/LIVBETTER/livbetter/NEWSHA/email/2026-12-01-gift-of-feeling-better/"
GC="https://www.joinlivbetter.com/gift-cards"; MEM="https://www.joinlivbetter.com/memberships"
r=stripes_top()
r+=band(MOSS,img(U,"1_masthead.jpg","Give the gift of feeling better. LIVBETTER gift cards from £30, any amount, any treatment: HBOT, red light, sauna and more. Sent by email in minutes, or posted from the clinic.",GC))
r+=button(MOSS,"Buy a gift card",GC,"0 20px 40px")
r+=tear(U,"tear_mp.png",PAPER)
r+=text(PAPER,"Hello {{contact.first_name}},",f"padding:30px 30px 0;font-family:{SANS};font-size:11px;line-height:16px;letter-spacing:4px;text-transform:uppercase;color:#5A5E4E;")
r+=band(PAPER,img(U,"2_membership.jpg","No. 01, membership, join in December: four months, pay for three. For you, or as a gift. Join in December and December is on us, then pay for January, February and March. LIVBase £225 a month, 20 credits. LIVResident £495 a month, 40 credits, share it between two people. LIVUltimate £795 a month, 80 credits, share with up to three people at home.",MEM))
r+=button(PAPER,"Choose a membership",MEM,"6px 20px 44px")
r+=tear(U,"tear_pm.png",MOSS)
r+=band(MOSS,img(U,"3_hbot.jpg","No. 02, the gift of HBOT: an hour under pressure. One session, 60 minutes, £95. For two, £130. Five sessions, £450. Ten sessions, £805. In 2020, researchers in Tel Aviv gave 35 healthy adults aged 64 and over 60 HBOT sessions across three months, then published changes they measured in blood-cell markers linked to ageing (Hachmo et al., Aging, 2020). The only HBOT chamber approved by BAPS.",GC))
r+=button(MOSS,"Give HBOT",GC,"0 20px 44px")
r+=tear(U,"tear_mp.png",PAPER)
AES="https://momence.com/appointments/43664?boardId=181696"
r+=band(PAPER,img(U,"4_aesthetics.jpg","No. 03, regenerative aesthetics: ready for the new year, with our Regenerative Aesthetic Practitioner, Aneesa. Next clinic day: Monday 7 December, 10am to 2pm. Microneedling, exosomes, skin boosters and polynucleotides. A free skin consultation and plan, and 20% off any treatment until 31 December. Spaces each Monday are limited.",AES))
r+=button(PAPER,"Book your free consultation",AES,"6px 20px 10px")
r+=text(PAPER,"Merry Christmas","padding:40px 30px 0;font-family:'Bodoni Moda',Didot,Georgia,serif;font-size:34px;line-height:40px;letter-spacing:2px;text-transform:uppercase;color:#1B1F14;")
r+=text(PAPER,"LIVBETTER &middot; 56 London End &middot; Beaconsfield HP9 2JH",f"padding:24px 30px 0;font-family:{SANS};font-size:11px;line-height:18px;letter-spacing:3px;text-transform:uppercase;color:#5A5E4E;")
r+=text(PAPER,'<a href="https://www.joinlivbetter.com" target="_blank" style="color:#1B1F14;text-decoration:none;">joinlivbetter.com</a> &middot; @livbetter.uk &middot; 01494 313616',f"padding:8px 30px 0;font-family:{SANS};font-size:16px;line-height:24px;color:#1B1F14;")
r+=text(PAPER,"Gift cards can be used on any treatment at LIVBETTER and are sent by email, or picked up or posted from the clinic. Membership offer: new LIVBase, LIVResident and LIVUltimate memberships bought in December 2026 get December 2026 free, followed by three paid months (January, February and March 2027). LIVResident can be shared between two people; LIVUltimate by up to three people in one household. Regenerative aesthetics: 20% off applies to treatments booked by 31 December 2026; a consultation is needed before any treatment. Research quoted: Hachmo et al., Aging, 2020; Zilberman-Itskovich et al., Scientific Reports, 2022; Hadanny et al., Aging, 2020. Treatments are for over-18s only. T&amp;Cs apply.",f"padding:24px 40px 22px;font-family:{SANS};font-size:12px;line-height:19px;color:#5A5E4E;")
r+=text(PAPER,'No longer want these emails? <a href="{{email.unsubscribe_link}}" target="_blank" style="color:#1B1F14;text-decoration:underline;">Unsubscribe</a>',f"padding:0 30px 26px;font-family:{SANS};font-size:12px;line-height:20px;color:#5A5E4E;")
r+=stripes_bottom()
open("gift_email.html","w").write(page("Give the gift of feeling better","Christmas gift cards from £30, the gift of HBOT, December free when you join a membership, and a free skin consultation on 7 December.",r))
