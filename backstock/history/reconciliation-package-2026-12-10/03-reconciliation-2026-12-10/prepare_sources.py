from pathlib import Path
import json, hashlib, shutil, zipfile, csv, re

ROOT = Path(__file__).resolve().parents[1]
RUN = Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p): return p.relative_to(ROOT).as_posix()
def write_json(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def csv_write(p, rows, fields):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('w', newline='', encoding='utf-8-sig') as f:
        w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

baseline = RUN/'evidence/baseline-files.json'
if not baseline.exists():
    paths=[p for p in ROOT.rglob('*') if p.is_file() and RUN not in p.parents and '00-canonical' not in p.parts and '04-upload-ready' not in p.parts]
    rows=[dict(path=rel(p),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(paths)]
    write_json(baseline,rows)
    dest=RUN/'originals/pre-reconciliation/README.md'; dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT/'README.md',dest)

orig=RUN/'originals/dec10-downloads'; orig.mkdir(parents=True,exist_ok=True)
downloads=Path('C:/Users/jrede/Downloads')
download_files=sorted(downloads.glob('TurboGoost-2026-12-10-conversation-notes*.zip'))
download_files += sorted(downloads.glob('2026-12-10-foundational-conversation-consolidated.md'))
download_files += sorted((downloads/'TurboGoost-2026-12-10-conversation-notes').rglob('*.md'))
recovered=[]
for p in download_files:
    dst=orig/p.relative_to(downloads); dst.parent.mkdir(parents=True,exist_ok=True)
    if dst.exists(): assert sha(dst)==sha(p),dst
    else: shutil.copy2(p,dst)
    assert sha(dst)==sha(p)
    recovered.append(dict(source=str(p),preserved_path=rel(dst),bytes=p.stat().st_size,sha256=sha(p),kind='downloaded_original'))
    if p.suffix=='.zip':
        with zipfile.ZipFile(dst) as z:
            assert z.testzip() is None
            for i in z.infolist():
                if i.is_dir():continue
                target=RUN/'originals/dec10-extracted'/i.filename
                assert target.resolve().is_relative_to((RUN/'originals/dec10-extracted').resolve())
                target.parent.mkdir(parents=True,exist_ok=True)
                data=z.read(i)
                if target.exists(): assert target.read_bytes()==data
                else: target.write_bytes(data)
                recovered.append(dict(source=str(p)+'!/'+i.filename,preserved_path=rel(target),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),kind='archive_member'))
csv_write(RUN/'RECOVERED-ORIGINALS.csv',recovered,['source','preserved_path','bytes','sha256','kind'])

allturns=[]; attachments=[]; linked=[]; chatrows=[]
for folder in sorted((RUN/'evidence/conversations').iterdir()):
    seen={}; pages=[]; title=''
    for f in sorted(folder.glob('page-*.json')):
        d=json.loads(f.read_text(encoding='utf-8'));title=d['thread']['title'];pages.append(d)
        for t in d.get('turns',[]):
            assert t['id'] not in seen, (folder,t['id'])
            seen[t['id']]=t
        for a in d.get('attachments',[]):
            entry=dict(conversation_id=folder.name,title=title,**a)
            if entry not in attachments:attachments.append(entry)
    for idx,d in enumerate(pages[:-1]):
        assert d['page']['hasMore'] and d['page']['nextCursor']
        assert d['page']['nextCursor'] in [t['id'] for t in d['turns']] or d['thread']['kind']=='codex'
    assert pages[-1]['page']['hasMore'] is False
    ordered=sorted(seen.values(),key=lambda t:t.get('startedAt') or 0)
    lines=['# '+title,'','Conversation: '+folder.name,'','Scope: all turns returned through cursor exhaustion. Tool-returned text is preserved; hidden branches and unexposed tool state are not included.','']
    for t in ordered:
        lines += ['## Turn '+t['id'],'']
        for i in t.get('items',[]):
            s=i.get('text') or '\n'.join(c.get('text','') for c in i.get('content',[]) if isinstance(c,dict))
            if not s:continue
            lines += ['### '+i['type']+' '+i.get('id',''),'',s,'']
            for ref in re.findall(r'sandbox:/[^\s)\]>]+',s):
                linked.append(dict(conversation_id=folder.name,turn_id=t['id'],item_id=i.get('id',''),reference=ref))
        allturns.append(dict(conversation_id=folder.name,**t))
    (folder/'TRANSCRIPT.md').write_text('\n'.join(lines),encoding='utf-8')
    chatrows.append(dict(conversation_id=folder.name,title=title,pages=len(pages),turns=len(ordered),last_page_has_more=False))
write_json(RUN/'evidence/conversation-coverage.json',chatrows)
write_json(RUN/'evidence/attachment-locations.json',attachments)
csv_write(RUN/'LINKED-ARTIFACT-REFERENCES.csv',linked,['conversation_id','turn_id','item_id','reference'])

# Check exposed attachments and preserve distinct original bytes by hash, without changing their source paths.
attrows=[]
for a in attachments:
    src=Path(a['path']); entry=dict(a)
    if src.is_file():
        digest=sha(src); safe=re.sub(r'[^A-Za-z0-9_. -]','_',src.name)
        dst=RUN/'originals/exposed-attachments'/digest[:12]/safe
        dst.parent.mkdir(parents=True,exist_ok=True)
        if not dst.exists():shutil.copy2(src,dst)
        assert sha(dst)==digest
        entry.update(status='original_bytes_preserved',sha256=digest,bytes=src.stat().st_size,preserved_path=rel(dst))
    else: entry.update(status='path_not_available')
    attrows.append(entry)
write_json(RUN/'evidence/attachment-recovery.json',attrows)
print(json.dumps(dict(baseline_files=len(json.loads(baseline.read_text())),download_entries=len(recovered),conversations=chatrows,exposed_attachments=len(attrows),missing_exposed_attachments=sum(a['status']!='original_bytes_preserved' for a in attrows)),indent=2))
