from pathlib import Path, PurePosixPath
import zipfile, hashlib, csv, io, json
root=Path('/mnt/data')
b=root/'turbogoost_collected'
entries=[
('2026-12-08T23:25:10Z','file_00000000a69c81f58f4efb087cd8cc89','batch-1/agentic-engineering-living-notes.md'),
('2026-12-09T00:11:02Z','file_000000007f7481f58ba0d526ac534ac3','batch-1/agentic-engineering-research-notes-2026-12-08.md'),
('2026-12-09T00:11:45Z','file_0000000004a481f5a106ce503d719bc8','batch-1/agentic-engineering-research-notes-2026-12-08_2.md'),
('2026-12-09T00:15:07Z','file_00000000861481f59934f76f6905fdf8','batch-1/agentic-engineering-research-notes-2026-12-08_3.md'),
('2026-12-09T00:16:22Z','file_00000000c79c81f5b0da806636dc999b','batch-1/agentic-engineering-research-notes-2026-12-08_4.md'),
('2026-12-09T00:24:50Z','file_00000000656081f583a92b616aca5f9a','batch-2/agentic-engineering-living-notes.md'),
('2026-12-09T00:24:50Z','file_0000000038f081f5a1372750dd344305','batch-2/agentic-engineering-research-notes-2026-12-08.md'),
('2026-12-09T00:20:56Z','file_00000000381c81f5b73eaab5a51c99f7','batch-2/agentic-engineering-living-notes_2.md'),
('2026-12-09T00:24:55Z','file_00000000d85881f5baf7c85ebbf908d2','batch-2/agentic-engineering-living-notes_3.md'),
('2026-12-09T02:28:25Z','file_00000000e74481f59e14e8a2adee0726','batch-2/agentic-engineering-living-notes_4.md'),
('2026-12-09T02:28:25Z','file_00000000e7d481f5870df7860ebc01ec','batch-3/agentic-engineering-research-notes-2026-12-08.md'),
('2026-12-09T02:28:30Z','file_00000000866481f58d241b6cd0702224','batch-3/agentic-engineering-living-notes.md'),
('2026-12-09T02:43:45Z','file_000000008ad881f5b22f447548dd6a17','batch-3/agentic-engineering-living-notes_2.md'),
('2026-12-09T02:43:45Z','file_0000000077f881f5b4e785dc7e0529d7','batch-3/agentic-engineering-research-notes-2026-12-08_2.md'),
('2026-12-09T02:44:33Z','file_000000008fdc81f5a5fcc6dc9d558cb7','batch-3/agentic-engineering-living-notes_3.md'),
('2026-12-09T02:44:33Z','file_000000004df081f5ad7a32f295836390','batch-4/agentic-engineering-research-notes-2026-12-08.md'),
('2026-12-09T02:40:32Z','file_00000000c8f481f59e27a2ffb580410a','batch-4/agentic-engineering-living-notes.md'),
('2026-12-09T02:44:36Z','file_00000000482c81f5bca9b1991a9d30cf','batch-4/agentic-engineering-living-notes_2.md'),
]
rows=[]; payload={}; hashes={}; original_names={}
def sha(data):return hashlib.sha256(data).hexdigest()
def add(path,data):
    assert path not in payload, path
    payload[path]=data
    return path

def row(kind,id,original,date,path,data,status,detail=''):
    rows.append(dict(source_kind=kind,source_file_id=id,original_name=original,uploaded_utc=date,archive_path=path,bytes=len(data) if data is not None else '',sha256=sha(data) if data is not None else '',status=status,detail=detail))

# The actual mounted current files are checked against the retrieved history.
for name in ['agentic-engineering-living-notes.md','agentic-engineering-research-notes-2026-12-08.md']:
    data=(root/name).read_bytes()
    assert sha(data) in [sha((b/p).read_bytes()) for _,_,p in entries]
    path=add('01-current-project-sources/'+name,data)
    hashes[sha(data)]=path

for dt,id,p in sorted(entries):
    data=(b/p).read_bytes(); h=sha(data)
    name='agentic-engineering-living-notes.md' if 'living-notes' in p else 'agentic-engineering-research-notes-2026-12-08.md'
    if h in hashes:
        path=hashes[h]
        status='recovered; identical bytes consolidated'
    else:
        safe=dt.replace(':','').replace('-','')
        path=add('03-history/'+safe+'_'+name,data)
        hashes[h]=path; status='recovered original bytes'
    row('conversation attachment',id,name,dt,path,data,status)

# Native report: readable text materialized, original native JSON was reported but absent on disk.
rpath=next((b/'report').glob('*.txt')); data=rpath.read_bytes()
assert data.startswith(b'# TurboGoost deep research round:')
path=add('01-current-project-sources/turbogoost-deep-research-round-imported-text.md',data)
row('imported deep research report','file_00000000201081faa41b485567b080e0','TurboGoost deep research round: orchestration, harness evolution, and the eight required criteria','2026-12-09T03:23:10Z',path,data,'recovered extracted text only','Original native JSON did not appear in the container; text extraction is unmodified; report refers to five separate exports not available here.')

# Retain original ZIP and individual members for convenient project upload.
corpus=root/'turbogoost-research-docs.zip'; data=corpus.read_bytes(); cp=add('04-original-archive/'+corpus.name,data)
row('existing project source','file_00000000f8f88212b8ef08fd6a2cd05d',corpus.name,'2026-12-09T03:26:20Z',cp,data,'recovered original bytes')
with zipfile.ZipFile(corpus) as z:
    assert z.testzip() is None
    members=[x for x in z.infolist() if not x.is_dir()]
    for info in members:
        part=PurePosixPath(info.filename)
        assert not part.is_absolute() and '..' not in part.parts
        data=z.read(info); path=add('02-original-research-corpus/'+str(part),data)
        row('member of existing project archive','file_00000000f8f88212b8ef08fd6a2cd05d',info.filename,'',path,data,'extracted original bytes')

missing=['agentic-engineering-research-notes-2026-12-08-updated.md','agentic-engineering-living-notes-updated.md','turbogoost-evidence-ledger-2026-12-08.csv','turbogoost-open-questions-2026-12-08.md','turbogoost-deep-research-round-2026-12-08.md']
for name in missing:
    row('link inside imported report','',name,'','',None,'not available as separate attachment','Referenced by report; not present in conversation file inventory or accessible container. Report text recovered separately; no fabricated substitute.')

manifest=io.StringIO(newline=''); w=csv.DictWriter(manifest,fieldnames=list(rows[0])); w.writeheader();w.writerows(rows)
add('MANIFEST.csv',manifest.getvalue().encode('utf-8'))
readme='''# TurboGoost conversation archive — December 8, 2026 (America/Detroit)

This archive collects the files that were actually available in the conversation and existing project archive. No research content has been rewritten.

## Recommended upload

1. Extract the ZIP locally.
2. Add the three files in `01-current-project-sources/` to the TurboGoost project's Sources. The notes are the latest available versions, not the separately linked exports from the imported report.
3. If you want the original criterion-by-criterion research corpus indexed individually, add the Markdown files from `02-original-research-corpus/turbogoost-research/`. The HTML and PDF variants are also preserved, but generally avoid uploading duplicate formats into active context.
4. Keep `03-history/` and `04-original-archive/` as archival backups, rather than mixing older notes with current active sources.

## Inventory

- 18 conversation-note attachment entries, all recovered as original bytes; five byte-identical duplicates consolidated (13 distinct versions total, of which two are current and eleven historical).
- One imported Deep Research report, preserved as its full extracted Markdown-formatted text. The original native JSON was reported by the file tool but did not appear on disk; it is not included.
- The original project ZIP, preserved byte-for-byte, and all 29 of its files extracted (including the index, Markdown, HTML and PDF documents).
- `MANIFEST.csv` records every attachment entry, original source identity, path, SHA-256 checksum, and status, and lists unavailable exports. UTC timestamps are used in version names.

## Unavailable separate exports

The imported report links to these files, but none was exposed as a separate conversation attachment or available in the local file inventory. They have not been fabricated or substituted:

'''+''.join('- `'+s+'`\n' for s in missing)+'''\nThe report itself is included as text. Its linked file paths have been preserved verbatim and may not resolve in this archive. No files were added to shared Project Sources automatically.
'''
add('README.md',readme.encode('utf-8'))
output=root/'TurboGoost-complete-conversation-files-2026-12-08.zip'
with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
    for path,data in sorted(payload.items()): z.writestr(path,data)
with zipfile.ZipFile(output) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(payload)
    assert all(sha(z.read(p))==sha(d) for p,d in payload.items())
    print('Validated ZIP:',output,output.stat().st_size,'bytes')
    print('Total ZIP files:',len(z.namelist()),'note entries:',len(entries),'unique note versions:',len(hashes),'original corpus files:',len(members))
    print('\n'.join(z.namelist()))
