import json,glob,csv
S='/tmp/claude-0/s/790802925134/scratchpad/parties'
agg=json.load(open(S+'/agg.json'))
OVR={'emailmsg':"Want statements, receipts and reminders sent to the party by email as well as by phone.",
'crm':"Want follow-up and visit schedules per customer, and customers placing orders through a catalogue link.",
'books':"Want several books or businesses in one login and to move a party from one book to another.",
'hide':"Want settled or inactive parties hidden from the main list, and several parties removed at once.",
'writeoff':"Cannot delete or close a customer while a balance remains; want to settle, write off bad debts, or give a discount at settlement.",
'labels':"Confused by 'you gave / you got' wording and colours, especially on the supplier side; want clear, consistent labels."}
lines={}
for p in glob.glob(S+'/in/*.tsv'):
    for l in open(p):
        a=l.rstrip('\n').split('\t',3)
        if len(a)==4: lines[int(a[0])]=(a[1],a[2],a[3])
def quotes(v,n=2):
    out=[];seen=set()
    cands=[lines[i] for i in v['ex'] if i in lines]
    cands.sort(key=lambda c:abs(len(c[2])-160))
    for app,star,t in cands:
        if t in seen: continue
        seen.add(t); t=t.strip().replace('|','/')
        if len(t)>260: t=t[:257].rsplit(' ',1)[0]+'…'
        out.append(f'"{t}" — {app}, {star}')
        if len(out)==n: break
    return out
def detail(k,v):
    if k in OVR: return OVR[k]
    d=sorted(v['details'],reverse=True)
    return d[0][1].replace('|','/') if d else ''
def sec(status):
    rows=[(k,v) for k,v in agg.items() if v['status']==status and v['req']+v['comp']+v['praise']>0]
    rows.sort(key=lambda kv:-(kv[1]['req']+kv[1]['comp']))
    return rows
md=["# Parties: features reviewers talk about that Vistaaro does not have","",
"Source: 14,921 reviews sorted into the Parties category from ten competitor apps on Google Play. The 8,529 with real content were read in full; the rest are short praise with no feature named.","",
"Compared against Vistaaro's Parties module as documented in `docs/modules/parties.md`, `docs/workflows/parties.md`, `docs/modules/payments.md` and the module code.","",
"**How to read the numbers.** *Asked for* = reviews requesting the feature or saying it is missing. *Complaints* = reviews saying the competitor's version is broken, limited or paywalled. *Praised* = reviews that like it. Counts come from reading, not exact matching, so treat them as approximate; the order is reliable, the last digit is not.","",
"## 1. Not in Vistaaro","",
"| # | Feature | Asked for | Complaints | Praised | What reviewers say |","|---|---|---:|---:|---:|---|"]
N=sec('N')
for i,(k,v) in enumerate(N,1):
    md.append(f"| {i} | {v['title']} | {v['req']} | {v['comp']} | {v['praise']} | {detail(k,v)} |")
md+=["","### In reviewers' words",""]
for i,(k,v) in enumerate(N,1):
    q=quotes(v)
    if not q: continue
    md.append(f"**{i}. {v['title']}**"); md.append("")
    md+= [f"- {x}" for x in q]; md.append("")
md+=["## 2. Partly in Vistaaro","",
"| Feature | Asked for | Complaints | Praised | What Vistaaro has today | What reviewers say |","|---|---:|---:|---:|---|---|"]
for k,v in sec('P'):
    md.append(f"| {v['title']} | {v['req']} | {v['comp']} | {v['praise']} | {v['note']} | {detail(k,v)} |")
md+=["","## 3. Already in Vistaaro (mentioned in reviews, no gap)","",
"| Feature | Asked for | Complaints | Praised | In Vistaaro as |","|---|---:|---:|---:|---|"]
for k,v in sec('H'):
    md.append(f"| {v['title']} | {v['req']} | {v['comp']} | {v['praise']} | {v['note']} |")
md+=["","## 4. Mentioned, but not a Parties feature","",
"| Topic | Asked for | Complaints | Praised | Note |","|---|---:|---:|---:|---|"]
for k,v in sec('X'):
    md.append(f"| {v['title']} | {v['req']} | {v['comp']} | {v['praise']} | {v['note']} |")
md.append("")
open('reviews_data/analysis/parties_feature_gaps.md','w').write('\n'.join(md))
with open('reviews_data/analysis/parties_features.csv','w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow(['feature','in_vistaaro','asked_for','complaints','praised','vistaaro_today','what_reviewers_say','example_1','example_2'])
    lab={'N':'no','P':'partly','H':'yes','X':'not a parties feature'}
    for st in 'NPHX':
        for k,v in sec(st):
            q=quotes(v)+['','']
            w.writerow([v['title'],lab[st],v['req'],v['comp'],v['praise'],v['note'],detail(k,v),q[0],q[1]])
for i,(k,v) in enumerate(N[:14],1): print(i,v['req'],v['comp'],v['praise'],v['title'][:70])
for st in 'PH':
    for k,v in sec(st):
        if k in('billwise','hide','books'): print(k,v['req'],v['comp'])
