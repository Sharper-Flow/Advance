from pathlib import Path
import csv,json,re,hashlib,zipfile,collections,urllib.parse

ROOT=Path(__file__).resolve().parents[1];RUN=Path(__file__).resolve().parent;DELIVERY=ROOT/'04-upload-ready'
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):return sha_bytes(p.read_bytes())
def rel(p):return p.relative_to(ROOT).as_posix()
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def csvwrite(p,rows,fields):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

baseline=json.loads((RUN/'evidence/baseline-files.json').read_text(encoding='utf-8'))
preserved=[]
for r in baseline:
    p=ROOT/r['path']
    assert p.is_file(),p
    if r['path']=='README.md':
        p=RUN/'originals/pre-reconciliation/README.md'
    assert sha(p)==r['sha256'],(p,'baseline mismatch')
    preserved.append(r)

write(ROOT/'README.md','''# TurboGoost project documentation

Start with the [canonical documentation index](00-canonical/INDEX.md), current December 10, 2026. The latest foundational notes are integrated into principles and decisions, architectural hypotheses, open questions, and the conversation continuation guide. External research is kept separately.

- [Current principles and decisions](00-canonical/our-work/principles-and-decisions.md)
- [External research and evidence](00-canonical/external-research/research-synthesis.md)
- [Reconciliation and historical differences](03-reconciliation-2026-12-10/RECONCILIATION.md)
- [Verification report](03-reconciliation-2026-12-10/VERIFICATION.md)
- [Missing originals and access gaps](03-reconciliation-2026-12-10/GAPS.csv)
- [Upload-ready sources and instructions](04-upload-ready/UPLOAD-INSTRUCTIONS.md)

Shared ChatGPT Project Sources have not been modified or independently verified. The deliverable is a verified local package for the accessible inventory; unavailable originals remain explicit gaps.

All original research, eleven historical note versions, earlier manifests, the prior combined notebook, and recovered December 10 originals remain preserved. The previous README is saved in [pre-reconciliation originals](03-reconciliation-2026-12-10/originals/pre-reconciliation/README.md). No original files were deleted.
''')

# Compare both pre-existing research ZIPs against all extracted members.
archive_checks=[]
for zp,dp in [(ROOT/'01-research-and-history/04-original-archive/turbogoost-research-docs.zip',ROOT/'01-research-and-history/02-original-research-corpus'),(ROOT/'02-recovery-records/originals/bundle-v001-d451bc80ccb8/turbogoost-research-docs.zip',ROOT/'02-recovery-records/preserved/bundle-v001-d451bc80ccb8')]:
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None
        members=[i for i in z.infolist() if not i.is_dir()]
        assert len(members)==29
        for i in members:
            p=dp/i.filename;assert p.is_file() and p.read_bytes()==z.read(i),p
        archive_checks.append(dict(path=rel(zp),members=len(members),status='PASS'))

# Validate the 18-entry historical attachment mapping, including duplicates and current/historical paths.
version_rows=list(csv.DictReader((ROOT/'01-research-and-history/MANIFEST.csv').open(encoding='utf-8-sig')))
version_checked=[]
for r in version_rows:
    ap=r.get('archive_path','')
    if ap and r.get('sha256'):
        p=ROOT/'01-research-and-history'/ap
        assert p.is_file() and sha(p)==r['sha256'],p
        version_checked.append(r)
note_rows=[r for r in version_checked if r['source_kind']=='conversation attachment']
assert len(note_rows)==18 and len(set(r['sha256'] for r in note_rows))==13

dec10=RUN/'originals/dec10-extracted/TurboGoost-notes'
ziprows=[]
for p in (RUN/'originals/dec10-downloads').glob('*.zip'):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        for i in z.infolist():
            if not i.is_dir():assert (RUN/'originals/dec10-extracted'/i.filename).read_bytes()==z.read(i)
    ziprows.append(sha(p))
assert len(ziprows)==6 and len(set(ziprows))==1
integration=list(csv.DictReader((RUN/'INTEGRATION-MAP.csv').open(encoding='utf-8-sig')))
assert len(integration)==17
assert len([r for r in integration if 'foundational-conversation' in r['source_path']])==10
for r in integration:assert (ROOT/r['canonical_destination'].split('#')[0]).exists()

coverage=json.loads((RUN/'evidence/conversation-coverage.json').read_text(encoding='utf-8'))
assert len(coverage)==6 and sum(c['turns'] for c in coverage)==336
assert all(c['last_page_has_more'] is False for c in coverage)
assert next(c for c in coverage if c['conversation_id'].startswith('6b180718'))['turns']==322
attachments=json.loads((RUN/'evidence/attachment-recovery.json').read_text(encoding='utf-8'))
assert len(attachments)==12 and all(a['status']=='original_bytes_preserved' and sha(ROOT/a['preserved_path'])==a['sha256'] for a in attachments)

# Create a small active upload set, leaving the complete originals in the preservation archive.
active=DELIVERY/'active-project-sources';active.mkdir(parents=True,exist_ok=True)
knowledge_paths=[ROOT/'00-canonical/our-work'/n for n in ['principles-and-decisions.md','architectural-hypotheses.md','open-questions.md','conversation-resume.md','project-instructions.md']]
knowledge=['# TurboGoost current project knowledge','','Current December 10, 2026. Canonical project agreements and proposals are separate from the external research source. Source paths below refer to the extracted full reconciliation package. Shared Project Sources synchronization is unverified.','']
for p in knowledge_paths:
    knowledge+=['---','','Canonical source: '+rel(p),'',p.read_text(encoding='utf-8'),'']
write(active/'TurboGoost-current-project-knowledge.md','\n'.join(knowledge))
research_paths=[ROOT/'00-canonical/external-research/research-synthesis.md',ROOT/'01-research-and-history/01-current-project-sources/agentic-engineering-research-notes-2026-12-08.md',ROOT/'01-research-and-history/01-current-project-sources/turbogoost-deep-research-round-imported-text.md']+sorted((ROOT/'01-research-and-history/02-original-research-corpus/turbogoost-research').glob('*.md'))
research=['# TurboGoost external research','','Retained research with original qualifications. Reconciliation is organizational; it does not independently validate external claims. Appended source bodies are verbatim UTF-8 text; source paths refer to the full extracted package. Historical sandbox links and citation tokens may be unavailable.','']
for p in research_paths:
    research+=['---','','Original source: '+rel(p),'SHA-256 of original file: '+sha(p),'',p.read_text(encoding='utf-8'),'']
write(active/'TurboGoost-external-research.md','\n'.join(research))
(active/'TurboGoost-evidence-ledger.csv').write_bytes((ROOT/'00-canonical/external-research/evidence-ledger.csv').read_bytes())
(DELIVERY/'project-instructions.txt').write_bytes((ROOT/'00-canonical/our-work/project-instructions.md').read_bytes())
for target,paths in [(active/'TurboGoost-current-project-knowledge.md',knowledge_paths),(active/'TurboGoost-external-research.md',research_paths)]:
    text=target.read_text(encoding='utf-8')
    for p in paths:assert p.read_text(encoding='utf-8') in text
active_rows=[dict(path=p.relative_to(DELIVERY).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(active.iterdir()) if p.is_file()]
assert len(active_rows)==3
csvwrite(DELIVERY/'ACTIVE-SOURCES-MANIFEST.csv',active_rows,['path','bytes','sha256'])

# Check current authored Markdown links; legacy source links stay intact and are outside this check.
authored=list((ROOT/'00-canonical').rglob('*.md'))+[ROOT/'README.md',RUN/'RECONCILIATION.md',DELIVERY/'UPLOAD-INSTRUCTIONS.md']
link_checks=[];missing=[]
future={str((RUN/'MANIFEST.csv').resolve()),str((RUN/'VERIFICATION.md').resolve())}
for p in authored:
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',link) or link.startswith('#'):continue
        target=link.split('#')[0]
        if not target:continue
        dest=(p.parent/urllib.parse.unquote(target)).resolve()
        ok=dest.exists() or str(dest) in future
        link_checks.append(dict(source=rel(p),target=link,status='PASS' if ok else 'FAIL'))
        if not ok:missing.append(link_checks[-1])
assert not missing,missing
csvwrite(RUN/'CURRENT-LINK-CHECK.csv',link_checks,['source','target','status'])

gaps=list(csv.DictReader((RUN/'GAPS.csv').open(encoding='utf-8-sig')))
report=f'''# TurboGoost verification report

Verified December 10, 2026, America/New_York. Accessible local and recovered conversation material is reconciled and packaged. **Global original-file completeness and shared ChatGPT Project Sources synchronization remain unverified.**

## Preservation checks

| Check | Result |
|---|---|
| Pre-existing workspace files | PASS — all {len(baseline)} baseline files preserved byte-for-byte; root README original retained in originals before its update |
| Original research archives | PASS — both original ZIPs pass CRC checks; all 29 members in each match their preserved extracted files byte-for-byte |
| Earlier attachment manifest | PASS — {len(version_checked)} entries with paths/hashes verified, including 18 note attachment entries mapping to 13 distinct versions |
| Historical note versions | PASS — all 11 historical files retained; line differences cataloged without deleting unique content |
| December 10 downloads | PASS — six original ZIP copies have the same SHA-256; all three note members match the preserved extracts; loose downloads retained |
| Exposed conversation attachments | PASS — all 12 reader-exposed attachment paths recovered and verified against preserved bytes |
| No deletion | PASS — every baseline path still exists; only root README changed, with its original retained |

## Integration and navigation checks

| Check | Result |
|---|---|
| December 10 foundational consolidation | PASS — all 10 source sections have canonical destinations |
| Governance refinement | PASS — all 7 source sections have canonical destinations |
| Research separation | PASS — our-work and external-research have separate canonical folders and separate active upload documents |
| Research coverage | PASS — 14 topic briefs, topic ledger, source index, and source-reference catalog retained |
| Current local links | PASS — {len(link_checks)} current authored file links resolve; original historical links remain unchanged and may be obsolete |
| Active upload documents | PASS — 3 files; each included canonical/source body is verified as present in its corresponding combined document |

The integration map is a reviewed content disposition record. File hashes and section counts establish preservation and navigation; they do not prove that every semantic nuance of every original belongs in a concise synthesis. Complete originals remain available.

## Conversation coverage

Five active ChatGPT project chats and one prior local packaging chat were read through cursor exhaustion: {sum(c['turns'] for c in coverage)} returned turns across {sum(c['pages'] for c in coverage)} reader pages. The main conversation has 322 returned turns across 33 pages. Raw reader JSON and readable transcripts are retained.

The project chat listing returned no next cursor. Reader exhaustion verifies the exposed turn sequence, not hidden branches, unexposed attachments, or full-fidelity account exports. The prior local chat response can contain reader-bounded tool-output previews. Earlier claimed file-entry counts are not used as recovered-file counts.

## Remaining gaps

GAPS.csv contains {len(gaps)} unresolved entries, including missing original files or later revisions, unexposed claimed entries, and live Project Sources access. Earlier original exports, older named packages, and the fourteen-criterion expansion are not fabricated. Visible instruction text and later research summaries are retained as response text and marked as derivatives where original bytes are unavailable.

No supported Project Sources mutation was available. Desktop access failed; no shared Project Sources or settings were changed. A prior assistant's claim that the research ZIP was registered is historical, not current readback. Upload and shared-source verification remain to be performed with the upload instructions.

## Manifest and package checks

The packaging procedure reads every master-manifest row back from disk, checks its size and SHA-256, creates the complete ZIP, checks CRC integrity, compares the ZIP entry inventory with the intended file set, and compares every member byte-for-byte with disk. DELIVERY-RECEIPT.json records actual package counts and the final ZIP SHA-256. The ZIP checksum is separate to avoid self-reference.

MANIFEST.csv, MANIFEST.json, and SHA256SUMS.txt exclude themselves. The delivery ZIP, its separate checksum, and receipt are outside the manifest and archive. All exclusions are explicit in MANIFEST.json. ZIP-level checksum and member readback cover the included manifest files.

This report becomes a successful verification result only when package_and_verify.py finishes successfully and produces the matching delivery receipt.
'''
write(RUN/'VERIFICATION.md',report)

archive=DELIVERY/'TurboGoost-reconciled-2026-12-10.zip'
receipt=DELIVERY/'DELIVERY-RECEIPT.json';checksum=DELIVERY/'TurboGoost-reconciled-2026-12-10.zip.sha256'
self_files={RUN/'MANIFEST.csv',RUN/'MANIFEST.json',RUN/'SHA256SUMS.txt'}
excluded=self_files|{archive,receipt,checksum}
files=sorted(p for p in ROOT.rglob('*') if p.is_file() and p not in excluded and '.git' not in p.parts and '__pycache__' not in p.parts)
rows=[]
groups=collections.defaultdict(list)
for p in files:groups[sha(p)].append(rel(p))
def role(p):
    s=rel(p)
    if s.startswith('00-canonical/our-work/'):return 'canonical_project_knowledge'
    if s.startswith('00-canonical/external-research/'):return 'canonical_research_guide'
    if s.startswith('01-research-and-history/03-history/'):return 'historical_original'
    if s.startswith('01-research-and-history/'):return 'retained_prior_collection'
    if s.startswith('02-recovery-records/'):return 'retained_prior_recovery'
    if '/originals/' in s:return 'preserved_original'
    if '/evidence/conversations/' in s:return 'recovered_conversation_record'
    if s.startswith('04-upload-ready/active-project-sources/'):return 'active_upload_source'
    if s.startswith('04-upload-ready/'):return 'upload_guidance'
    if s.startswith('03-reconciliation-2026-12-10/'):return 'reconciliation_record'
    return 'entry_point_or_retained_prior_synthesis'
for p in files:
    digest=sha(p);rows.append(dict(path=rel(p),role=role(p),bytes=p.stat().st_size,sha256=digest,byte_identical_group=digest[:16] if len(groups[digest])>1 else '',group_members=len(groups[digest])))
csvwrite(RUN/'MANIFEST.csv',rows,['path','role','bytes','sha256','byte_identical_group','group_members'])
meta=dict(schema_version=1,date='2026-12-10',timezone='America/New_York',scope='Inventoried accessible material; missing originals and shared Project Sources explicitly excluded from completeness claim',shared_project_sources='not_modified_not_live_verified',files=len(rows),unique_sha256=len(groups),manifest_excludes=[rel(p) for p in sorted(excluded)],files_manifest='MANIFEST.csv',checksum_file='SHA256SUMS.txt',baseline_preserved=len(baseline),conversations=coverage)
write(RUN/'MANIFEST.json',json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
write(RUN/'SHA256SUMS.txt',''.join(r['sha256']+'  '+r['path']+'\n' for r in rows))
for r in csv.DictReader((RUN/'MANIFEST.csv').open(encoding='utf-8-sig')):
    p=ROOT/r['path'];assert p.stat().st_size==int(r['bytes']) and sha(p)==r['sha256'],p

package_files=sorted(files+list(self_files))
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in package_files:z.write(p,'TurboGoost/'+rel(p))
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(set(z.namelist()))==len(package_files)
    assert set(z.namelist())=={'TurboGoost/'+rel(p) for p in package_files}
    for p in package_files:assert z.read('TurboGoost/'+rel(p))==p.read_bytes(),p
digest=sha(archive)
write(checksum,digest+'  '+archive.name+'\n')
result=dict(status='PASS',date='2026-12-10',archive_path=str(archive),archive_bytes=archive.stat().st_size,archive_sha256=digest,archive_members=len(package_files),manifest_files=len(rows),unique_payload_sha256=len(groups),baseline_files_preserved=len(baseline),original_research_members_verified_per_archive=29,note_attachment_entries_verified=18,distinct_note_versions=13,dec10_zip_copies_preserved=6,exposed_attachments_preserved=12,conversation_turns=sum(c['turns'] for c in coverage),conversation_reader_pages=sum(c['pages'] for c in coverage),dec10_integration_sections=17,current_local_links_checked=len(link_checks),active_sources=active_rows,unresolved_gap_entries=len(gaps),shared_project_sources='not_modified_not_live_verified',completeness='Verified for inventoried accessible material, not all unavailable originals or live shared sources')
write(receipt,json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
