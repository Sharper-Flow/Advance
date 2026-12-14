"""Model-free semantic-organization measures over a folder of markdown files.
Usage: python3 -I orgmeasure.py <root_dir> [--exclude dir ...]
Measures: index coverage, link reachability from the root README, orphan rate,
broken links, cheapest tokens-to-locate along index links (Dijkstra, cost = tokens of
files read before arriving), hops, unit size distribution. Tokens = chars/4 (rough)."""
import os, re, sys, json, heapq, statistics as st
root = os.path.abspath(sys.argv[1]); excl = set(sys.argv[sys.argv.index('--exclude')+1:]) if '--exclude' in sys.argv else set()
LINK = re.compile(r'\[[^\]]*\]\(([^)\s#]+)(?:#[^)]*)?\)')
files, dirs = {}, []
for d, ds, fs in os.walk(root):
    rel = os.path.relpath(d, root)
    ex = any(rel == e or rel.startswith(e + os.sep) for e in excl)
    if not ex: dirs.append(rel)
    for f in fs:
        p = os.path.join(d, f)
        files[os.path.relpath(p, root)] = os.path.getsize(p)
isex = lambda f: any(f.startswith(e + os.sep) for e in excl)
md = {f: s for f, s in files.items() if f.endswith('.md') and not isex(f)}
tok = lambda f: files[f] / 4
def resolve(src, target):
    if re.match(r'^[a-z]+:', target): return None
    p = os.path.normpath(os.path.join(os.path.dirname(src), target))
    if p in files: return p
    if os.path.isdir(os.path.join(root, p)):
        r = os.path.join(p, 'README.md') if p != '.' else 'README.md'
        return r if r in files else ('DIR', p)
    return ('BROKEN', p)
edges, broken = {f: set() for f in md}, []
for f in md:
    txt = open(os.path.join(root, f), encoding='utf-8', errors='replace').read()
    for t in LINK.findall(txt):
        r = resolve(f, t)
        if r is None: continue
        if isinstance(r, tuple):
            if r[0] == 'BROKEN': broken.append((f, t))
            continue
        if r in md: edges[f].add(r)
start = 'README.md'
dist, hops = {start: 0.0}, {start: 0}
pq = [(0.0, start)]
while pq:
    c, u = heapq.heappop(pq)
    if c > dist[u]: continue
    for v in edges.get(u, ()):
        nc = c + tok(u)  # must read u (an index) to learn v's path
        if nc < dist.get(v, 1e18): dist[v] = nc; hops[v] = hops[u] + 1; heapq.heappush(pq, (nc, v))
def tier(f): return f.split(os.sep)[0] if os.sep in f else '(top)'
out = {}
for name, sel in [('all', list(md)), ('core', [f for f in md if tier(f) == 'core']), ('backstock', [f for f in md if tier(f) == 'backstock'])]:
    if not sel: continue
    reach = [f for f in sel if f in dist]
    ttl = sorted(dist[f] for f in reach if f != start)
    sizes = sorted(tok(f) for f in sel)
    q = lambda xs, p: round(xs[min(len(xs)-1, int(p*len(xs)))]) if xs else None
    out[name] = dict(units=len(sel), reachable=len(reach), orphan_rate=round(1-len(reach)/len(sel), 3),
        tokens_to_locate_p50=q(ttl, .5), tokens_to_locate_p90=q(ttl, .9), tokens_to_locate_max=q(ttl, 1),
        hops_p50=q(sorted(hops[f] for f in reach), .5), hops_max=max((hops[f] for f in reach), default=None),
        unit_tokens_p50=q(sizes, .5), unit_tokens_p90=q(sizes, .9), unit_tokens_max=q(sizes, 1),
        units_over_8k_tokens=sum(1 for s in sizes if s > 8000))
seldirs = [d for d in dirs]
out['dir_index_coverage'] = round(sum(1 for d in seldirs if os.path.join(d, 'README.md').lstrip('./') in files or (d == '.' and 'README.md' in files)) / len(seldirs), 3)
out['dirs'] = len(seldirs); out['broken_links'] = len(broken); out['broken_examples'] = broken[:8]
out['orphans_examples'] = sorted(f for f in md if f not in dist)[:12]
idx = sorted(((tok(f), f) for f in md if f.endswith('README.md')), reverse=True)[:5]
out['largest_indexes_tokens'] = [(round(a), b) for a, b in idx]
print(json.dumps(out, indent=1))
