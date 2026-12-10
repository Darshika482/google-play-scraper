"""Merge reader output into a feature gap report for one module.

Usage: python scripts/feature_gap.py <groups-module> <reader-dir> <out-prefix>
  e.g. python scripts/feature_gap.py items_gap_groups /path/to/items reviews_data/analysis/items
"""
import collections, csv, glob, importlib, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
mod = importlib.import_module(sys.argv[1]); S = sys.argv[2]; OUT = sys.argv[3]
agg = collections.OrderedDict((g[0], dict(title=g[1], status=g[2], note=g[3], req=0, comp=0, praise=0, ex=[], details=[])) for g in mod.G)
un = []; nrev = 0
for p in sorted(glob.glob(S + '/out/*.json')):
    for f in json.load(open(p))['features']:
        name = f['feature'].strip().lower()
        for g in mod.G:
            if re.search(g[4], name):
                a = agg[g[0]]; break
        else:
            un.append((f.get('requested', 0) + f.get('complaint', 0), name)); continue
        a['req'] += f.get('requested', 0); a['comp'] += f.get('complaint', 0); a['praise'] += f.get('praised', 0)
        a['ex'] += [int(x) for x in f.get('examples', []) if str(x).isdigit()]
        a['details'].append((f.get('requested', 0) + f.get('complaint', 0), f.get('detail', '')))
lines = {}
for p in glob.glob(S + '/in/*.tsv'):
    for l in open(p):
        a = l.rstrip('\n').split('\t', 3)
        if len(a) == 4: lines[int(a[0])] = (a[1], a[2], a[3])

def quotes(v, n=2):
    out = []; seen = set()
    cands = [lines[i] for i in v['ex'] if i in lines]
    cands.sort(key=lambda c: abs(len(c[2]) - 160))
    for app, star, t in cands:
        if t in seen: continue
        seen.add(t); t = t.strip().replace('|', '/')
        if len(t) > 260: t = t[:257].rsplit(' ', 1)[0] + '…'
        out.append('"{}" — {}, {}'.format(t, app, star))
        if len(out) == n: break
    return out

def detail(k, v):
    if k in mod.OVR: return mod.OVR[k]
    d = sorted(v['details'], reverse=True)
    return d[0][1].replace('|', '/') if d else ''

def sec(status):
    rows = [(k, v) for k, v in agg.items() if v['status'] == status and v['req'] + v['comp'] + v['praise'] > 0]
    rows.sort(key=lambda kv: -(kv[1]['req'] + kv[1]['comp']))
    return rows

md = ["# {}: features reviewers talk about that Vistaaro does not have".format(mod.TITLE), "",
      "Source: the {:,} reviews with real content in this category, from ten competitor apps on Google Play, read in full.".format(len(lines)), "",
      "Compared against Vistaaro as documented in {}.".format(mod.DOCS), "",
      "**How to read the numbers.** *Asked for* = reviews requesting the feature or saying it is missing. *Complaints* = reviews saying the competitor's version is broken, limited or paywalled. *Praised* = reviews that like it. Counts come from reading, not exact matching, so treat them as approximate; the order is reliable, the last digit is not.", "",
      "## 1. Not in Vistaaro", "", "| # | Feature | Asked for | Complaints | Praised | What reviewers say |", "|---|---|---:|---:|---:|---|"]
N = sec('N')
for i, (k, v) in enumerate(N, 1):
    md.append("| {} | {} | {} | {} | {} | {} |".format(i, v['title'], v['req'], v['comp'], v['praise'], detail(k, v)))
md += ["", "### In reviewers' words", ""]
for i, (k, v) in enumerate(N, 1):
    q = quotes(v)
    if q: md += ["**{}. {}**".format(i, v['title']), ""] + ["- " + x for x in q] + [""]
md += ["## 2. Partly in Vistaaro", "", "| Feature | Asked for | Complaints | Praised | What Vistaaro has today | What reviewers say |", "|---|---:|---:|---:|---|---|"]
for k, v in sec('P'):
    md.append("| {} | {} | {} | {} | {} | {} |".format(v['title'], v['req'], v['comp'], v['praise'], v['note'], detail(k, v)))
md += ["", "## 3. Already in Vistaaro (mentioned in reviews, no gap)", "", "| Feature | Asked for | Complaints | Praised | In Vistaaro as |", "|---|---:|---:|---:|---|"]
for k, v in sec('H'):
    md.append("| {} | {} | {} | {} | {} |".format(v['title'], v['req'], v['comp'], v['praise'], v['note']))
md += ["", "## 4. Mentioned, but not a feature of this module", "", "| Topic | Asked for | Complaints | Praised | Note |", "|---|---:|---:|---:|---|"]
for k, v in sec('X'):
    md.append("| {} | {} | {} | {} | {} |".format(v['title'], v['req'], v['comp'], v['praise'], v['note']))
md.append("")
open(OUT + '_feature_gaps.md', 'w').write('\n'.join(md))
with open(OUT + '_features.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.writer(fh); w.writerow(['feature', 'in_vistaaro', 'asked_for', 'complaints', 'praised', 'vistaaro_today', 'what_reviewers_say', 'example_1', 'example_2'])
    lab = {'N': 'no', 'P': 'partly', 'H': 'yes', 'X': 'not a feature of this module'}
    for st in 'NPHX':
        for k, v in sec(st):
            q = quotes(v) + ['', '']
            w.writerow([v['title'], lab[st], v['req'], v['comp'], v['praise'], v['note'], detail(k, v), q[0], q[1]])
for st in 'NPHX':
    for k, v in sec(st): print(st, v['req'], v['comp'], v['praise'], k, '|', detail(k, v)[:110])
print('UNMATCHED', sorted(un, reverse=True))
