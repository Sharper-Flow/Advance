"""Throwaway prototype: a thin Go code map (M1 symbols + name-level call edges) with capped verbs."""
import sys, os, json, time, hashlib, sqlite3
import tree_sitter_go as tsgo
from tree_sitter import Language, Parser
GO = Language(tsgo.language()); P = Parser(GO)

def build(root, db):
    con = sqlite3.connect(db); c = con.cursor()
    c.executescript("create table if not exists f(path primary key, h);create table if not exists d(name,kind,path,line,recv);create table if not exists e(caller,callee,path,line);")
    seen = {r[0]: r[1] for r in c.execute("select path,h from f")}; n = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [x for x in dn if not x.startswith('.') and x != 'graphify-out']
        for f in fn:
            if not f.endswith('.go'): continue
            p = os.path.relpath(os.path.join(dp, f), root); b = open(os.path.join(dp, f), 'rb').read()
            h = hashlib.sha256(b).hexdigest()
            if seen.get(p) == h: continue
            n += 1; c.execute("delete from d where path=?", (p,)); c.execute("delete from e where path=?", (p,))
            c.execute("insert or replace into f values(?,?)", (p, h))
            def walk(node, fnname):
                t = node.type
                if t in ('function_declaration', 'method_declaration', 'type_spec'):
                    nm = node.child_by_field_name('name').text.decode()
                    recv = node.child_by_field_name('receiver')
                    c.execute("insert into d values(?,?,?,?,?)", (nm, t.split('_')[0], p, node.start_point[0]+1, recv.text.decode() if recv else None))
                    if t != 'type_spec': fnname = nm
                if t == 'call_expression':
                    fx = node.child_by_field_name('function')
                    if fx.type == 'selector_expression': fx = fx.child_by_field_name('field')
                    if fx.type in ('identifier', 'field_identifier'):
                        c.execute("insert into e values(?,?,?,?)", (fnname, fx.text.decode(), p, node.start_point[0]+1))
                for ch in node.children: walk(ch, fnname)
            walk(P.parse(b).root_node, None)
    con.commit(); return n

def q(db, verb, arg, cap=20):
    c = sqlite3.connect(db).cursor()
    if verb == 'where':
        rows = list(c.execute("select kind,name,path,line from d where name=?", (arg,)))
        if len(rows) > 1: print(f"ambiguous: {len(rows)} definitions")
        for r in rows[:cap]: print(f"def {r[1]} {r[2]}:{r[3]} [{r[0]}]")
        if not rows: print("none")
    elif verb == 'uses':
        tot = c.execute("select count(*), count(distinct path) from e where callee=?", (arg,)).fetchone()
        print(f"{tot[0]} call sites in {tot[1]} files (name-level, unresolved)")
        for r in c.execute("select path,count(*) from e where callee=? group by path order by 2 desc limit ?", (arg, cap)): print(f"  {r[0]} x{r[1]}")
        if tot[1] > cap: print(f"  ... {tot[1]-cap} more files; cursor: --offset {cap}")
    elif verb == 'outline':
        for r in c.execute("select line,kind,name from d where path=? order by line", (arg,)): print(f"{arg}:{r[0]} {r[1]} {r[2]}")

if __name__ == '__main__':
    if sys.argv[1] == 'build':
        t = time.time(); n = build(sys.argv[2], sys.argv[3]); print(f"parsed {n} files in {time.time()-t:.2f}s")
    else: q(sys.argv[2], sys.argv[1], sys.argv[3])
