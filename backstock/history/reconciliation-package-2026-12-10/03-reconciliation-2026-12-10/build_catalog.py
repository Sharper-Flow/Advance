from pathlib import Path
import json,csv,re,hashlib,collections,urllib.parse,difflib

ROOT=Path(__file__).resolve().parents[1];RUN=Path(__file__).resolve().parent
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def outcsv(p,rows,fields):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def rel(p):return p.relative_to(ROOT).as_posix()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

corpus=ROOT/'01-research-and-history/02-original-research-corpus/turbogoost-research'
topics=sorted(p for p in corpus.glob('*.md') if not p.name.startswith('00-'))
questions=[
('Bounded recursive task scopes and composition','Over-decomposition and missing capabilities; compare simpler baselines.'),
('Sufficient isolated context with preserved intent and dependencies','Lost constraints, polluted shared context, and compression errors.'),
('Inspectable adaptable control flow and execution strategy','Graph mutation, generated scripts, and training are different intervention classes.'),
('Capability recruitment within scope and authority','Extra agents can add correlated mistakes and coordination cost.'),
('Evidence changes plans and invalidates stale dependencies','Revisions can regress outcomes; retained knowledge needs independent validation.'),
('Joint model, task, tools, and harness effectiveness','No universal infrastructure level; reported benchmark effects may not transfer.'),
('Independent outcome checks, stop conditions, and escalation','Self-confirmation, incorrect acceptance criteria, and fallible verifiers.'),
('Preserved goals, constraints, provenance, and acceptance','Workflow compliance does not establish correct intent.'),
('Provenance-aware reconciliation of results','Agreement is not independent evidence; synthesis can hide qualifications.'),
('Authoritative persistent state and resumable work','Persistence, context presence, and authorization are separate properties.'),
('Ownership, interference, integration, and version checks','Isolation versus shared writers depends on coordination assumptions.'),
('Resource bounds and explicit termination outcomes','More rounds can increase cost or error; include failed attempts.'),
('Execution traces, diagnosis, replay, and outcome evaluation','Instrumentation alone is not proof; avoid evaluating only completed attempts.'),
('Capabilities, trust boundaries, untrusted data, independent enforcement','No prompt or generated validator is a complete security boundary.')]
ledger=[];index=['# TurboGoost external research source index','','The originals below are preserved unchanged. Topic identifiers follow archive filenames. This inventory does not independently validate their reported findings.','','## Fourteen original topic briefs','']
for p,(focus,limits) in zip(topics,questions):
    stem=p.stem;n=stem[:2];title=stem[3:].replace('-',' ')
    variants=[x for x in corpus.glob(stem+'.*')]
    index.append('- ['+n+' '+title+'](../../'+rel(p)+') — '+', '.join(x.suffix[1:].upper() for x in sorted(variants)))
    ledger.append(dict(id='R'+n,topic=n,title=title,source_path=rel(p),source_sha256=sha(p),finding_or_question=focus,limitations=limits,validation_status='Preserved topic synthesis; original qualifications govern. No external re-audit in this reconciliation.'))
index+=['','## Other retained sources','','- [Original living notes](../../01-research-and-history/01-current-project-sources/agentic-engineering-living-notes.md): conversation decisions mixed with research summaries; current project status is superseded by our-work.','- [Original research notebook](../../01-research-and-history/01-current-project-sources/agentic-engineering-research-notes-2026-12-08.md): source ledgers, mechanisms, reported metrics, limitations, lineage, Charcoal and decision models.','- [Imported report text](../../01-research-and-history/01-current-project-sources/turbogoost-deep-research-round-imported-text.md).','- [Native report attachment JSON](../../02-recovery-records/originals/report-v001-a2ee78c63009/deep-research-attachment.json), independently retained alongside the extracted text.','- [Original 29-file research ZIP](../../01-research-and-history/04-original-archive/turbogoost-research-docs.zip).','- [Eleven historical note versions](../../01-research-and-history/03-history/) and [18-entry attachment mapping](../../01-research-and-history/MANIFEST.csv).','- [Earlier combined synthesis with complete appendices](../../TurboGoost-research-notebook.md).','','## Research updates available only in the conversation','','Read turns 430816bd-be3e-4e39-a804-cf6d89ea934e and 93b5c7cf-3638-4b03-84db-742467337aa7 in the [preserved transcript](../../03-reconciliation-2026-12-10/evidence/conversations/6b180718-01dc-83ea-88fd-75aab0401111/TRANSCRIPT.md). The standalone fourteen-criterion expansion and newer claimed notebooks are not recovered originals.','','See [source references](SOURCE-REFERENCES.csv) for URL occurrences with local line references and [gaps](../../03-reconciliation-2026-12-10/GAPS.csv) for unresolved original files.','']
write(ROOT/'00-canonical/external-research/source-index.md','\n'.join(index))
outcsv(ROOT/'00-canonical/external-research/evidence-ledger.csv',ledger,list(ledger[0]))

# Retain external URL occurrences and nearby source text, without fabricating paper metadata.
sources=topics+[ROOT/'01-research-and-history/01-current-project-sources/agentic-engineering-research-notes-2026-12-08.md',ROOT/'01-research-and-history/01-current-project-sources/turbogoost-deep-research-round-imported-text.md']
sources += sorted((RUN/'evidence/conversations').glob('*/TRANSCRIPT.md'))
urlrows=[]
for p in sources:
    lines=p.read_text(encoding='utf-8').splitlines();heading=''
    for line_no,line in enumerate(lines,1):
        if line.startswith('#'):heading=line.lstrip('# ').strip()
        for u in re.findall(r'https?://[^\s<>"\]\)\uE000-\uF8FF]+',line):
            u=u.rstrip('.,;')
            urlrows.append(dict(reference_id='URL'+str(len(urlrows)+1).zfill(5),url=u,source_path=rel(p),line=line_no,section=heading,source_excerpt='\n'.join(lines[max(0,line_no-2):min(len(lines),line_no+3)]),validation_status='Reference preserved from source; not live-checked during reconciliation'))
outcsv(ROOT/'00-canonical/external-research/SOURCE-REFERENCES.csv',urlrows,['reference_id','url','source_path','line','section','source_excerpt','validation_status'])

# Recover the complete evergreen instruction block from visible conversation text as a derivative, not original file bytes.
turn='526fde2a-a218-47b1-ba77-0e7b4f50c748';instructions=''
for p in (RUN/'evidence/conversations/6b180718-01dc-83ea-88fd-75aab0401111').glob('page-*.json'):
    for t in json.loads(p.read_text(encoding='utf-8'))['turns']:
        if t['id']==turn:
            for i in t['items']:
                s=i.get('text','')
                m=re.search(r':::writing[^\n]*\n(.*?)\n:::',s,re.S)
                if m:instructions=m.group(1)
assert instructions
write(RUN/'recovered-text/project-instructions-from-conversation.md','# Recovery provenance\n\nVerbatim visible instruction block from conversation turn '+turn+'. This is recovered response text, not the missing standalone file.\n\n'+instructions+'\n')

# Every source section has an explicit canonical disposition, including historical-only sections.
sectionrows=[]
for p in sorted((ROOT/'01-research-and-history').rglob('*.md'))+[ROOT/'TurboGoost-research-notebook.md']+sorted((RUN/'originals/dec10-extracted').rglob('*.md')):
    for n,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
        if not line.startswith('#'):continue
        if '/03-history/' in '/'+rel(p):dest='Preserved historical source; consult newer canonical state'
        elif 'research' in p.name or 'research-corpus' in rel(p):dest='00-canonical/external-research/research-synthesis.md; full source unchanged'
        else:dest='00-canonical/our-work/principles-and-decisions.md; full source unchanged'
        sectionrows.append(dict(source_path=rel(p),line=n,heading=line,destination=dest,preservation='Original file retained byte-for-byte'))
outcsv(RUN/'SOURCE-SECTION-CATALOG.csv',sectionrows,['source_path','line','heading','destination','preservation'])

# All exposed linked sandbox artifact names are accounted for; claim counts are not file inventories.
links=list(csv.DictReader((RUN/'LINKED-ARTIFACT-REFERENCES.csv').open(encoding='utf-8-sig')))
oldgaps=list(csv.DictReader((ROOT/'02-recovery-records/UNAVAILABLE.csv').open(encoding='utf-8-sig')))
allrefs=sorted(set(r['reference'] for r in links)|set(r['original_reference'] for r in oldgaps if r['original_reference'].startswith('sandbox:')))
special={
'TurboGoost-2026-12-10-conversation-notes.zip':('original_bytes_recovered','03-reconciliation-2026-12-10/originals/dec10-downloads/TurboGoost-2026-12-10-conversation-notes.zip'),
'2026-12-10-foundational-conversation-consolidated.md':('original_bytes_recovered','03-reconciliation-2026-12-10/originals/dec10-extracted/TurboGoost-notes/2026-12-10-foundational-conversation-consolidated.md'),
'decision-governance-refinement-2026-12-10.md':('original_bytes_recovered','03-reconciliation-2026-12-10/originals/dec10-extracted/TurboGoost-notes/decision-governance-refinement-2026-12-10.md'),
'agentic-engineering-living-notes.md':('earlier_original_recovered_latest_claimed_revision_unavailable','01-research-and-history/01-current-project-sources/agentic-engineering-living-notes.md'),
'agentic-engineering-research-notes-2026-12-08.md':('earlier_original_recovered_latest_claimed_revision_unavailable','01-research-and-history/01-current-project-sources/agentic-engineering-research-notes-2026-12-08.md'),
'TurboGoost-project-instructions.md':('visible_instruction_text_recovered_original_file_unavailable','03-reconciliation-2026-12-10/recovered-text/project-instructions-from-conversation.md')}
art=[];gaps=[]
for ref in allrefs:
    name=ref.rsplit('/',1)[-1]
    if ref.startswith('sandbox:/C:'):
        status='historical_local_path';alternative='See canonical index; older recovery directory was renamed in prior organization.'
    elif name=='README.md' and 'TurboGoost-notes/' in ref:
        status='original_bytes_recovered';alternative='03-reconciliation-2026-12-10/originals/dec10-extracted/TurboGoost-notes/README.md'
    else:status,alternative=special.get(name,('original_bytes_unavailable','Visible discussion retained in conversation transcript; derivative canonical docs are not original replacements.'))
    row=dict(original_reference=ref,name=name,status=status,available_material=alternative)
    art.append(row)
    if status not in ['original_bytes_recovered','historical_local_path']:gaps.append(row)
gaps.append(dict(original_reference='Shared ChatGPT TurboGoost Project Sources',name='Live source inventory and synchronization',status='not_accessible_not_modified',available_material='Upload-ready package; current Project Sources completeness cannot be certified.'))
gaps.append(dict(original_reference='Assistant claims of 37 accessible entries and 22/40/41/46-file packages',name='Unexposed historical file entries',status='inventory_not_independently_recovered',available_material='Preserved visible messages; do not infer unseen file names or treat counts as recovered originals.'))
outcsv(RUN/'ARTIFACT-STATUS.csv',art,['original_reference','name','status','available_material'])
outcsv(RUN/'GAPS.csv',gaps,['original_reference','name','status','available_material'])

integration=[]
dec10=RUN/'originals/dec10-extracted/TurboGoost-notes/2026-12-10-foundational-conversation-consolidated.md'
dests={1:'principles-and-decisions.md#working-framework',2:'principles-and-decisions.md#decision-authority-and-change-control',3:'principles-and-decisions.md#protected-intent-and-an-evolving-engineering-plan',4:'principles-and-decisions.md#discovery-and-engineering-agreements',5:'principles-and-decisions.md#agent-native-code-and-knowledge',6:'principles-and-decisions.md#just-in-time-context',7:'architectural-hypotheses.md',8:'open-questions.md',9:'principles-and-decisions.md#provenance',10:'conversation-resume.md'}
for line_no,line in enumerate(dec10.read_text(encoding='utf-8').splitlines(),1):
    m=re.match(r'## (\d+)\. (.*)',line)
    if m:
        n=int(m.group(1));integration.append(dict(source_path=rel(dec10),source_line=line_no,source_section=m.group(2),canonical_destination='00-canonical/our-work/'+dests[n],status='Integrated; source preserved unchanged'))
gov=RUN/'originals/dec10-extracted/TurboGoost-notes/decision-governance-refinement-2026-12-10.md'
for n,line in enumerate(gov.read_text(encoding='utf-8').splitlines(),1):
    if line.startswith('## '):integration.append(dict(source_path=rel(gov),source_line=n,source_section=line[3:],canonical_destination='00-canonical/our-work/open-questions.md' if 'question' in line.lower() or 'discussion' in line.lower() else '00-canonical/our-work/principles-and-decisions.md',status='Integrated; source preserved unchanged'))
outcsv(RUN/'INTEGRATION-MAP.csv',integration,['source_path','source_line','source_section','canonical_destination','status'])

# Identify unique historical content without deleting or collapsing any historical file.
versions=list(csv.DictReader((ROOT/'01-research-and-history/MANIFEST.csv').open(encoding='utf-8-sig')))
unique=[]
for p in sorted((ROOT/'01-research-and-history/03-history').glob('*.md')):
    current=ROOT/'01-research-and-history/01-current-project-sources'/re.sub(r'^\d{8}T\d{6}Z_','',p.name)
    current_lines=set(current.read_text(encoding='utf-8').splitlines()) if current.exists() else set()
    extras=[line for line in p.read_text(encoding='utf-8').splitlines() if line.strip() and line not in current_lines]
    unique.append(dict(path=rel(p),sha256=sha(p),lines_not_identical_in_latest_available=len(extras),status='Entire version preserved unchanged; line differences may be semantic equivalents or superseded content.'))
outcsv(RUN/'HISTORY-COMPARISON.csv',unique,['path','sha256','lines_not_identical_in_latest_available','status'])
print(json.dumps(dict(topic_briefs=len(topics),reference_occurrences=len(urlrows),unique_reference_urls=len(set(r['url'] for r in urlrows)),source_sections=len(sectionrows),integration_sections=len(integration),artifact_references=len(art),gap_entries=len(gaps),historical_versions_compared=len(unique)),indent=2))
