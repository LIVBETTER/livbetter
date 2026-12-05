import re
m=open('fw_01.html').read()
m=m.replace('<span class="lbl">The LIV Café</span>','<span class="lbl">Members’ Week</span>').replace('<span class="lbl">56 London End</span>','<span class="lbl">24 – 27 November</span>')
m=m.replace('Tomorrow · Friday 20 November','This week only · Until Friday')
m=m.replace('Half price<br>drinks','Members’<br>Week')
m=m.replace('A morning to celebrate our new café.','Our best offers of the year, until Black Friday.')
m=m.replace('<div class="big">50% OFF</div><span class="lbl">Every drink<br>on the menu</span>','<div class="big">+£50</div><span class="lbl">On every £100<br>of gift cards</span>')
m=m.replace('<div class="big">9 – 12</div><span class="lbl">Friday morning<br>at The LIV Café</span>','<div class="big">FRIDAY</div><span class="lbl">A surprise<br>in store</span>')
open('mw_01.html','w').write(m)

open('mw_02.html','w').write('''<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
#s{background:#F1EEE5}
.wrap{padding:40px 40px 18px;text-align:center}
.lbl.k{color:var(--soft);font-size:9px}
h2{font-size:46px;line-height:.98;margin-top:16px;color:var(--ink)}
.s{font-size:18px;color:var(--ink);margin-top:12px}
.cards{display:block;width:500px;margin:20px auto 0}
.deal{display:flex;margin:8px 10px 0;border:1px solid var(--frame);padding:4px;background:var(--card3)}
.deal>div{flex:1;border:1px solid var(--rule);padding:16px 8px 14px}
.deal>div+div{border-left:0}
.deal .n{font-family:var(--bod);font-size:30px;line-height:1;color:var(--moss);font-variation-settings:"opsz" 96}
.deal .l{font:500 8.5px/1.5 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:var(--soft);margin-top:8px}
.body{font:14.5px/1.75 var(--sans);color:var(--muted);margin:22px auto 0;max-width:460px}
.body b{color:var(--ink);font-weight:600}
</style></head><body>
<div class="sec" id="s"><div class="wrap">
  <div class="lbl k">No. 01 · Gift cards · Until Friday</div>
  <h2 class="bod">Give one,<br>get £50</h2>
  <p class="it s">For every £100 you spend, a £50 bonus card for you.</p>
  <img class="cards" src="assets/cards.png" alt="">
  <div class="deal"><div><div class="n">£100</div><div class="l">You spend</div></div><div><div class="n">+£50</div><div class="l">Bonus card<br>for you</div></div><div><div class="n">£250</div><div class="l">Most bonus,<br>on £500</div></div></div>
  <p class="body">Give an amount or an experience, like a single HBOT. Sent by email in minutes, or <b>pick one up or have it posted</b> from the clinic. The bonus card is yours to keep.</p>
</div></div></body></html>''')

open('mw_03.html','w').write('''<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
.wrap{padding:50px 40px 30px;position:relative}
.num{position:absolute;right:34px;top:34px;font-family:var(--bod);font-size:150px;line-height:1;color:transparent;-webkit-text-stroke:1px rgba(244,241,233,.28);font-variation-settings:"opsz" 96}
.lbl.k{color:var(--lime);font-size:9px}
h2{font-size:46px;line-height:.98;margin-top:18px}
.it.s{font-size:18px;color:rgba(244,241,233,.9);margin-top:12px}
.box{position:relative;margin:32px 10px 0;border:1px solid rgba(244,241,233,.4);padding:5px}
.box>div{border:1px solid rgba(244,241,233,.16);padding:6px 26px}
.t{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding:18px 0;border-bottom:1px solid rgba(244,241,233,.16)}
.t:last-child{border-bottom:0}
.t .n{font-family:var(--bod);font-size:22px;letter-spacing:.04em;text-transform:uppercase;font-variation-settings:"opsz" 72}
.t .n em{font-style:italic;color:var(--lime);font-size:15px;letter-spacing:0;text-transform:none;margin-right:10px}
.t .d{font:500 9px/1.4 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:rgba(244,241,233,.65);text-align:right}
.foot{text-align:center;margin-top:26px;font-family:var(--bod);font-style:italic;font-size:17px;color:rgba(244,241,233,.92)}
</style></head><body>
<div class="sec moss" id="s"><div class="wrap">
  <div class="num">02</div>
  <div class="lbl k">No. 02 · Membership</div>
  <h2 class="bod">Start now,<br>keep this price</h2>
  <p class="it s">Join during Members’ Week and lock in today’s rate.</p>
  <div class="box"><div>
    <div class="t"><span class="n"><em>i.</em>Price locked</span><span class="d">For 12 months</span></div>
    <div class="t"><span class="n"><em>ii.</em>A guest on us</span><span class="d">One HBOT Duo<br>session for a friend</span></div>
    <div class="t"><span class="n"><em>iii.</em>Your trial counts</span><span class="d">£99 pass taken off<br>your first month</span></div>
  </div></div>
  <p class="foot">Hard-shell HBOT, full-body red light, sauna, PEMF and compression.</p>
</div></div></body></html>''')

open('mw_04.html','w').write('''<html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>
.wrap{padding:44px 40px 24px;text-align:center}
.lbl.k{color:var(--soft);font-size:9px}
h2{font-size:46px;line-height:.98;margin-top:16px;color:var(--ink)}
.s{font-size:18px;color:var(--ink);margin-top:12px}
.env{width:300px;height:170px;margin:30px auto 0;background:var(--moss) var(--grain);position:relative;transform:rotate(-2deg);box-shadow:0 10px 20px rgba(40,30,20,.22);overflow:hidden}
.env:before{content:"";position:absolute;left:0;top:0;width:0;height:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:92px solid #22330D}
.env img{position:absolute;left:50%;top:66px;width:44px;margin-left:-22px}
.env span{position:absolute;bottom:18px;left:0;right:0;font:500 8.5px/1 var(--sans);letter-spacing:.3em;text-transform:uppercase;color:var(--lime)}
.body{font:14.5px/1.75 var(--sans);color:var(--muted);margin:28px auto 0;max-width:460px}
.body b{color:var(--ink);font-weight:600}
.ig{margin:22px auto 0;max-width:430px;border-top:1px solid var(--rule);padding-top:18px;font-family:var(--bod);font-style:italic;font-size:16px;color:var(--ink)}
</style></head><body>
<div class="sec paper" id="s"><div class="wrap">
  <div class="lbl k">No. 03 · Black Friday · 27 November</div>
  <h2 class="bod">Something’s<br>waiting</h2>
  <p class="it s">Come in on Friday. That’s all we’re saying.</p>
  <div class="env"><img src="assets/lb-white.png" alt=""><span>For you</span></div>
  <p class="body">Visit the clinic or <b>The LIV Café</b> on Black Friday and there’ll be a little something waiting for you at 56 London End.</p>
  <p class="ig">And on Thursday, three gift cards to win on our Instagram, @livbetter.uk.</p>
</div></div></body></html>''')

s=open('07_signoff_email.html').read()
s=s.replace('See you tomorrow','See you this week')
s=re.sub(r'<p class="tc">.*?</p>','<p class="tc">Gift card bonus: for every £100 spent on LIVBETTER gift cards from 24 to 27 November 2026, get a £50 bonus card, up to £250 bonus on a £500 spend (maximum £500 per customer). Membership offer applies to new memberships started during Members’ Week. Instagram giveaway terms are on the post. Offers cannot be used with any other offer or discount. Treatments are for over-18s only. T&amp;Cs apply.</p>',s,flags=re.S)
open('mw_05.html','w').write(s)
