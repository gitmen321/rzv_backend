"""Editable source for the RZV screen-share PDFs.

Run this file to regenerate the two HTML masters, then print them with a
Chromium browser at 100% scale using the included @page size.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent

CSS = r"""
@page { size: 13.333333in 7.5in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #edf2f7; color: #16304d; font-family: Arial, Helvetica, sans-serif; }
.slide { position: relative; width: 1280px; height: 720px; background: #fbfdff; overflow: hidden; page-break-after: always; break-after: page; }
.slide:last-child { page-break-after: auto; break-after: auto; }
.topbar { position:absolute; left:0; top:0; width:1280px; height:12px; background:#1767a8; }
.kicker { position:absolute; left:42px; top:34px; font-size:17px; font-weight:700; color:#1767a8; letter-spacing:1.8px; text-transform:uppercase; }
.title { position:absolute; left:42px; top:63px; font-size:34px; font-weight:800; letter-spacing:-.4px; }
.sub { position:absolute; left:42px; top:109px; font-size:17px; color:#526d86; }
.foot { position:absolute; left:42px; bottom:19px; color:#71869b; font-size:12px; }
.num { position:absolute; right:42px; bottom:18px; color:#71869b; font-size:13px; font-weight:700; }
.card { position:absolute; border:2px solid #b6cbe0; border-radius:15px; background:white; padding:15px 17px; box-shadow:0 3px 13px rgba(32,80,120,.07); }
.card.blue { background:#eaf3ff; border-color:#6c9dca; }
.card.teal { background:#e9f8f6; border-color:#62aaa2; }
.card.amber { background:#fff6df; border-color:#d8aa50; }
.card.red { background:#fff0ee; border-color:#d8867c; }
.card .h { font-size:20px; font-weight:800; margin-bottom:8px; }
.card .b { font-size:16px; line-height:1.3; color:#38536f; }
.boundary { position:absolute; border:2px dashed #84a8c8; border-radius:22px; background:#f1f7fd; }
.boundary-label { position:absolute; font-size:15px; font-weight:800; color:#396b96; text-transform:uppercase; letter-spacing:1px; }
.label { position:absolute; font-size:14px; font-weight:700; color:#44627f; background:#fbfdff; padding:2px 5px; border-radius:4px; white-space:nowrap; }
.pill { position:absolute; border-radius:20px; background:#deecf8; color:#225982; font-size:14px; font-weight:700; padding:7px 12px; }
.note { position:absolute; border-left:5px solid #d5a03c; background:#fff7e7; padding:10px 14px; font-size:15px; line-height:1.3; color:#5d4b30; }
svg.arrows { position:absolute; inset:0; width:1280px; height:720px; pointer-events:none; }
.note-slide .title { font-size:31px; }
.note-slide .sub { font-size:16px; }
.note-card { position:absolute; background:white; border:1.5px solid #c2d4e5; border-radius:14px; padding:17px 20px; }
.note-card h2 { font-size:20px; margin:0 0 10px; color:#1767a8; }
.note-card p { font-size:17px; line-height:1.42; margin:0 0 9px; }
.note-card li { font-size:16px; line-height:1.4; margin:0 0 7px; }
.note-card ul { padding-left:21px; margin:0; }
.mono { font-family: Consolas, 'Courier New', monospace; font-size:15px; }
.muted { color:#61768a; }
@media screen { body { width:1280px; margin:20px auto; } .slide { margin-bottom:20px; box-shadow:0 15px 40px #8ba0b844; } }
"""

def div(cls, x, y, w, h, content, extra=''):
    return f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{content}</div>'

def card(x,y,w,h,head,body='',tone=''):
    return div('card '+tone,x,y,w,h,f'<div class="h">{head}</div><div class="b">{body}</div>')

def label(x,y,s):
    return div('label',x,y,0,0,s,'width:auto;height:auto;')

def line(x1,y1,x2,y2,color='#5b86ab',dash=False):
    d=' stroke-dasharray="6 5"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3" marker-end="url(#arrow)"{d}/>'

def path(points,color='#5b86ab',dash=False):
    d=' stroke-dasharray="6 5"' if dash else ''
    return f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3" marker-end="url(#arrow)"{d}/>'

def arrows(*items):
    return '<svg class="arrows" viewBox="0 0 1280 720"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="#5b86ab"/></marker></defs>'+''.join(items)+'</svg>'

def slide(n,kicker,title,sub,content,footer='RZV BACKEND  /  CODE-VERIFIED VIEW'):
    return f'<section class="slide"><div class="topbar"></div><div class="kicker">{kicker}</div><div class="title">{title}</div><div class="sub">{sub}</div>{content}<div class="foot">{footer}</div><div class="num">{n} / 4</div></section>'

def architecture():
    a=[]
    a.append(div('boundary',245,151,755,477,''))
    a.append(div('boundary-label',268,166,360,25,'NODE / EXPRESS BACKEND - DOCKER IMAGE CONFIGURED'))
    a.append(arrows(
        line(218,338,268,338), line(438,338,466,338), line(638,338,662,338),
        path('970,285 1024,285'), path('970,448 1024,448'),
        path('620,269 620,208 1131,208 1131,247'), line(268,427,218,427)))
    a.append(card(38,275,180,175,'User / app','External client<br/>one frontend boundary','blue'))
    a.append(card(268,269,170,175,'HTTP API','/api routes<br/>JSON request + response','blue'))
    a.append(card(466,269,172,164,'Access gates','Bearer JWT + active user<br/>ADMIN role on admin routes','teal'))
    a.append(card(662,222,308,262,'Business modules','<b>Auth</b> - login, refresh, register<br/><b>Users</b> - profile, wallet reads<br/><b>Rewards</b> - daily / referral credits<br/><b>Admin</b> - wallet adjustments<br/><b>Audit</b> - admin action record','blue'))
    a.append(card(1024,247,218,112,'MongoDB','Users, Wallets,<br/>TokenTransactions, AuditLogs','teal'))
    a.append(card(1024,408,218,112,'Redis','Rate-limit counters;<br/>admin read cache','amber'))
    a += [label(50,247,'HTTPS + bearer token'),label(106,450,'JSON response'),label(265,236,'route + body'),label(466,236,'verify / authorize'),label(986,263,'docs'),label(986,426,'keys'),label(773,182,'active User lookup')]
    a.append(div('note',270,547,687,58,'WHY: one backend process owns rules; MongoDB stores wallet truth. Redis accelerates selected reads and limits selected routes.'))
    return slide(1,'01 / SYSTEM','Backend-centered architecture','Configured boundaries shown; live hosting and network topology are unverified.',''.join(a))

def sequence():
    a=[]
    cols=[(43,180,'Admin client'),(253,210,'API + gates'),(490,210,'Admin service'),(735,207,'Repositories'),(984,247,'MongoDB')]
    for x,w,name in cols:
        a.append(card(x,151,w,54,name,'','blue' if name=='Admin service' else ''))
    a.append(div('boundary',483,305,742,338,'' ,'background:#f3f9ff;border-color:#7fa9ca;'))
    a.append(div('boundary-label',501,308,590,22,'DB TRANSACTION: WALLET + LEDGER'))
    ar=[]
    for x in [132,358,595,838,1107]:
        ar.append(f'<line x1="{x}" y1="205" x2="{x}" y2="635" stroke="#c2d4e5" stroke-width="2" stroke-dasharray="5 6"/>')
    ar += [line(132,230,358,230),line(358,275,595,275),line(595,352,838,352),line(838,386,1107,386),line(1107,434,595,434,'#c46e62'),line(595,470,358,470,'#c46e62'),line(1107,518,838,518),line(838,550,1107,550),line(595,589,1107,589),line(595,620,358,620),line(358,620,132,620)]
    a.append(arrows(*ar))
    a += [label(120,210,'PATCH /api/admin/users/:id/wallet'),label(247,246,'JWT + active user; ADMIN role; Redis limit; validate ID/body'),
          label(489,286,'target exists; no self-adjust; read old wallet'),label(660,329,'DEBIT 15; start transaction'),
          label(856,367,'filter: user + balance >= 15; $inc -15'),
          div('pill',499,406,225,29,'IF NO MATCH: rollback', ''),label(741,412,'null -> INSUFFICIENT_BALANCE'),
          label(390,446,'409 JSON error'),div('pill',499,493,196,29,'ELSE: commit', ''),
          label(870,496,'updated Wallet'),label(861,532,'insert DEBIT ledger, same session'),
          label(765,569,'commit transaction'),label(405,597,'200 JSON result')]
    a.append(div('note',42,647,1195,35,'After commit: WALLET_UPDATED attempts Redis cache invalidation; audit log is written separately.','padding:6px 12px;font-size:14px;'))
    return slide(2,'02 / TRANSACTION','Admin wallet debit: 15 tokens','Fictional starting balance 40 -> 25; failure if balance is below 15.',''.join(a))

def data():
    a=[]
    a.append(arrows(line(640,285,267,362),line(640,285,624,362),line(640,285,993,362)))
    a.append(card(470,156,340,130,'users','_id: ObjectId (document key)<br/>role: user | admin; isActive<br/>Auth and target lookup','blue'))
    a.append(card(42,362,325,220,'wallets','user: ObjectId -> users._id <b>unique</b><br/>balance: Number, default 0, min 0<br/><br/><b>Meaning:</b> current token total<br/>Debit uses atomic $inc with >= filter','teal'))
    a.append(card(456,362,336,220,'tokentransactions','user: ObjectId -> users._id<br/>type: CREDIT | DEBIT; amount; reason<br/>source: admin; createdAt<br/><br/><b>Meaning:</b> one wallet movement record','blue'))
    a.append(card(876,362,362,220,'auditlogs','adminId -> users._id<br/>targetedUserId -> users._id<br/>action: WALLET_BALANCE_ADJUST<br/><br/><b>Meaning:</b> admin action record after commit','amber'))
    a += [label(217,318,'one wallet per user'),label(559,318,'many ledger records'),label(961,318,'many admin actions')]
    a.append(div('note',42,610,1196,58,'Unique ledger index: (user, reason, createdAt). createdAt is an exact timestamp, not a per-day idempotency key. Audit write is outside the wallet transaction.'))
    return slide(3,'03 / DATA MODEL','MongoDB collections for the debit','Only collections read or written by the selected flow.',''.join(a))

def security():
    a=[]
    a.append(card(40,166,370,183,'1  Access token + role','Login issues JWT access token.<br/>Protected route verifies bearer JWT, then loads an active User.<br/>Admin routes require ADMIN role.','blue'))
    a.append(card(455,166,370,183,'2  Redis rate limiting','Selected routes increment a Redis counter with expiry.<br/>Admin wallet PATCH has a 60-second limit of 50.<br/>If Redis is unavailable, limiter passes through.','amber'))
    a.append(card(870,166,370,183,'3  Redis read cache','Selected admin GET routes cache JSON for 60 seconds.<br/>Wallet update event attempts invalidation after commit.<br/>Daily claim itself is not cached.','teal'))
    a.append(arrows(line(410,257,455,257),line(825,257,870,257)))
    a.append(card(40,398,570,181,'Configured runtime + CI','Dockerfile: Node 20 Alpine; port 3000; server.js.<br/>CI: npm test on pushes / PRs to main.<br/>Server connects to MongoDB and attempts Redis.','blue'))
    a.append(card(670,398,570,181,'What checkout cannot prove','No orchestration manifest found.<br/>CI result, live deployment, MongoDB transaction support,<br/>and Redis availability are unverified.<br/>Auth tests exist; no wallet/reward test found.','red'))
    a.append(div('note',40,608,1200,54,'Reliability boundary: wallet and ledger share a DB transaction. Redis invalidation and audit write run after commit; neither is part of that transaction.'))
    return slide(4,'04 / SECURITY + RELIABILITY','Controls and runtime boundaries','Configured behavior from source files; no claim of verified live infrastructure.',''.join(a))

def doc(body):
    return '<!doctype html><html><head><meta charset="utf-8"><title>RZV Interview</title><style>'+CSS+'</style></head><body>'+body+'</body></html>'

def notes():
    page1='''<section class="slide note-slide"><div class="topbar"></div><div class="kicker">PRIVATE / WALKTHROUGH</div><div class="title">Opener and code path</div><div class="sub">Admin wallet debit - fictional user Asha, balance 40, debit 15.</div>
    <div class="note-card" style="left:42px;top:157px;width:1196px;height:185px"><h2>30-60 second opener</h2><p>"An admin needs to correct a user's token balance without letting it go negative or losing the ledger entry. The request enters an Express admin route, where a bearer token, active account, ADMIN role, rate limit, and request fields are checked. The service rejects self-adjustment, then starts a MongoDB transaction. A conditional debit updates the wallet only when the balance covers the amount, and a DEBIT record is saved in the same session. A miss returns 409; success commits before cache invalidation and audit logging. The tradeoff is that the core balance and ledger are atomic, while the post-commit audit and cache work are separate."</p></div>
    <div class="note-card" style="left:42px;top:365px;width:575px;height:305px"><h2>Open these files in order</h2><ul class="mono">
    <li>src/app.js:32-42 - route mount</li><li>src/admin/admin.routes.js:66-70 - PATCH chain</li><li>src/middlewares/auth.middleware.js:12-45 - JWT/user</li><li>src/middlewares/authorizeRole.js:4-18 - role</li><li>src/middlewares/admin.middleware.js:3-13,32-62 - validation</li><li>src/admin/admin.controller.js:109-125 - response</li><li>src/admin/admin.service.js:182-259 - business + transaction</li></ul></div>
    <div class="note-card" style="left:638px;top:365px;width:600px;height:305px"><h2>Continue into persistence</h2><ul class="mono">
    <li>src/repositories/wallet.repository.js:61-74 - guarded $inc</li><li>src/repositories/tokenTransaction.repository.js:100-103 - ledger save</li><li>src/models/Wallet.js:3-20 - one wallet / balance</li><li>src/models/TokenTransaction.js:3-44 - record / index</li><li>src/models/Audit.js:3-56 - audit document</li><li>src/middlewares/errorHandler.js:37-80 - 409 mapping</li><li>src/infrastructure/cache/cache.listener.js:4-7 - event</li></ul></div><div class="foot">PRIVATE NOTES / DO NOT SCREEN SHARE</div><div class="num">1 / 2</div></section>'''
    page2='''<section class="slide note-slide"><div class="topbar"></div><div class="kicker">PRIVATE / WALKTHROUGH</div><div class="title">Short answers and limits</div><div class="sub">Distinguish implementation, configured infrastructure, and live behavior.</div>
    <div class="note-card" style="left:42px;top:157px;width:575px;height:495px"><h2>Likely questions</h2>
    <p><b>Atomic balance updates?</b> The debit is one MongoDB findOneAndUpdate with user and balance >= amount in its filter, then $inc -amount. The ledger save shares the session; both commit together.</p>
    <p><b>Retries / idempotency?</b> No idempotency key on admin wallet PATCH. A client retry after an uncertain success can debit twice. The ledger's unique (user, reason, createdAt) index uses exact time and does not prevent that.</p>
    <p><b>Redis?</b> It holds rate-limit counters and caches selected admin GET responses. A wallet update emits an in-process event to clear admin caches. If Redis is down, limiter and cache middleware pass through.</p>
    <p><b>Failures?</b> Insufficient funds gives null from guarded debit, transaction abort, then 409. A ledger write failure aborts the same transaction. After commit, audit failure may still produce an error response.</p></div>
    <div class="note-card" style="left:638px;top:157px;width:600px;height:495px"><h2>Evidence and honest limits</h2>
    <p><b>Tests:</b> Existing integration tests cover login, registration, and invalid email verification. No wallet or reward test was found. Do not claim the selected transaction has a passing test.</p>
    <p><b>Deployment:</b> Dockerfile specifies one Node image and port 3000. A GitHub Actions workflow runs <span class="mono">npm test</span> on main pushes and PRs. MongoDB and Redis connections are configured in code. Live topology, CI run status, transaction support, and Redis health are <b>unverified</b>.</p>
    <p><b>One improvement:</b> Fix the amount guard in <span class="mono">validAdjustBalance</span>. It uses <span class="mono">if (!amount > 0)</span>, which does not reject a negative number. Require a finite positive number and test negative debits. This is <b>proposed</b>.</p>
    <p class="muted"><b>Useful code:</b> src/admin/admin.service.js:196-259; src/repositories/wallet.repository.js:61-74; src/models/TokenTransaction.js:37-44; src/middlewares/rateLimit.middleware.js:12-38; src/middlewares/cache.middleware.js:5-43; Dockerfile:1-13; .github/workflows/ci.yaml:3-36.</p></div>
    <div class="foot">PRIVATE NOTES / DO NOT SCREEN SHARE</div><div class="num">2 / 2</div></section>'''
    return doc(page1+page2)

if __name__ == '__main__':
    (OUT/'RZV_Architecture_Source.html').write_text(doc(architecture()+sequence()+data()+security()),encoding='utf-8')
    (OUT/'RZV_Private_Notes_Source.html').write_text(notes(),encoding='utf-8')
    import sys, re
    if '--previews' in sys.argv:
        preview = OUT/'.previews'
        preview.mkdir(exist_ok=True)
        for i, page in enumerate((architecture(), sequence(), data(), security()), 1):
            (preview/f'architecture_{i}.html').write_text(doc(page), encoding='utf-8')
        for i, page in enumerate(re.findall(r'<section class="slide note-slide">.*?</section>', notes(), re.S), 1):
            (preview/f'notes_{i}.html').write_text(doc(page), encoding='utf-8')
    print('Wrote HTML masters in', OUT)
