from pathlib import Path, PurePosixPath
import csv
import hashlib
import io
import json
import re
import zipfile
from datetime import datetime
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
ROOT = BASE / 'TurboGoost-conversation-recovery-2026-12-08'
ROOT.mkdir(exist_ok=False)
ZIP_SOURCE = Path(r'C:\Users\jrede\AppData\Local\Temp\codex-file-preview-vA1138\turbogoost-research-docs.zip')
REPORT_SOURCE = Path(r'C:\Users\jrede\AppData\Local\Temp\codex-file-preview-KNCQNg\TurboGoost deep research round_ orchestration, harness evolution, and the eight required criteria')
records = []

def digest(data):
    return hashlib.sha256(data).hexdigest()

def save(rel, data, kind, source, original='', status='recovered', version='available-v001', **extra):
    if isinstance(data, str):
        data = data.encode('utf-8')
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    record = dict(path=rel, bytes=len(data), sha256=digest(data), kind=kind,
                  source=source, original_name=original, status=status, version=version, **extra)
    records.append(record)
    return record

zip_data = ZIP_SOURCE.read_bytes()
report_data = REPORT_SOURCE.read_bytes()
bundle_version = 'bundle-v001-' + digest(zip_data)[:12]
report_version = 'report-v001-' + digest(report_data)[:12]
report = json.loads(report_data)
save(f'originals/{bundle_version}/turbogoost-research-docs.zip', zip_data, 'original_attachment',
     'Research Document Updates; 6b18c8ff-d92c-83ea-ae2c-ba689c75962f', ZIP_SOURCE.name)
save(f'originals/{report_version}/deep-research-attachment.json', report_data, 'original_attachment',
     'Find article by Rob West; 6b180718-01dc-83ea-88fd-75aab0401111', REPORT_SOURCE.name,
     note='Original attachment had no extension; JSON extension added after inspecting format. Bytes unchanged.')

with zipfile.ZipFile(io.BytesIO(zip_data)) as z:
    assert z.testzip() is None
    for info in z.infolist():
        if info.is_dir():
            continue
        name = PurePosixPath(info.filename)
        assert not name.is_absolute() and '..' not in name.parts
        data = z.read(info)
        save(f'preserved/{bundle_version}/{name.as_posix()}', data, 'preserved_archive_member',
             'turbogoost-research-docs.zip', info.filename,
             zip_timestamp=list(info.date_time), note='ZIP timestamp retained as metadata; timezone unspecified.')
        if name.suffix == '.md':
            save(f'current-for-project-upload/research/{name.name}', data, 'current_available_copy',
                 f'preserved/{bundle_version}/{name.as_posix()}', name.name,
                 status='latest_available_not_globally_verified',
                 note='Byte-identical Markdown copy from the only recovered bundle; not a replacement for missing consolidated notebooks.')

message = report['widget_state']['report_message']
body = '\n\n'.join(x for x in message['content']['parts'] if isinstance(x, str))
save(f'exports/{report_version}/report-verbatim.md', body, 'verbatim_text_export',
     f'originals/{report_version}/deep-research-attachment.json',
     note='Exact report text from JSON parts. Native citation tokens and original sandbox links retained; not the original standalone Markdown file.')
references = message.get('metadata', {}).get('content_references', [])
save(f'exports/{report_version}/citation-metadata.json', json.dumps(references, ensure_ascii=False, indent=2),
     'citation_metadata_export', f'originals/{report_version}/deep-research-attachment.json')
save(f'exports/{report_version}/source-searches.json', json.dumps(report.get('source_searches', []), ensure_ascii=False, indent=2),
     'source_searches_export', f'originals/{report_version}/deep-research-attachment.json',
     note='Recovered source-search records, not newly verified sources or downloaded external papers.')

portable = body
for ref in references:
    token = ref.get('matched_text')
    links = []
    for item in ref.get('items') or []:
        for entry in [item] + (item.get('supporting_websites') or []):
            url = entry.get('url')
            title = entry.get('title') or entry.get('attribution') or url
            if url and url not in [u for _, u in links]:
                links.append((title.replace('[', '(').replace(']', ')'), url))
    if token and links:
        portable = portable.replace(token, '(' + '; '.join(f'[{title}]({url})' for title, url in links) + ')')
portable = re.sub(r'\[([^\]]+)\]\((sandbox:/mnt/data/[^)]+)\)',
                  lambda m: m.group(1) + ' — original linked file unavailable; recorded in UNAVAILABLE.csv', portable)
header = ('> Recovered text export from the uploaded deep research attachment. This is a new portable export, '
          'not the original standalone Markdown file. Citation links come from retained attachment metadata; '
          'research claims were not rechecked. Statements below about creating or preserving other files are '
          'historical report text and do not establish that those originals were recovered.\n\n')
save('current-for-project-upload/deep-research-round__recovered-v001.md', header + portable,
     'current_available_derived_export', f'exports/{report_version}/report-verbatim.md',
     status='recovered_report_text_not_original_standalone_file',
     note='Citation tokens converted using embedded metadata; unavailable sandbox links labeled. Research wording otherwise retained.')

missing = []
for label, link in re.findall(r'\[([^\]]+)\]\((sandbox:/mnt/data/[^)]+)\)', body):
    missing.append(dict(name=PurePosixPath(link).name, description=label, original_reference=link,
                        availability='original_bytes_unavailable',
                        reason='Linked in recovered report; no retrievable file reference or local attachment was exposed.',
                        recovered_alternative='current-for-project-upload/deep-research-round__recovered-v001.md' if 'standalone' in label else 'None'))
missing.append(dict(name='Historical versions / earlier conversation attachments (individual names unknown)',
                    description='Earlier assistant message claimed 18 file entries, including historical versions.',
                    original_reference='Find article by Rob West; message 83477e12-74a0-4c62-ad9b-4be9e56308e6',
                    availability='inventory_and_original_bytes_unavailable',
                    reason='Reader exposed only five recent exchanges and one attachment, with no older-page cursor. The claimed 18-entry count cannot be independently reconciled.',
                    recovered_alternative='None; do not infer that 29 archive members correspond to those 18 entries.'))

def csv_text(rows):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()

save('UNAVAILABLE.csv', csv_text(missing), 'recovery_inventory', 'Recovered report links and limited conversation history', version='new-recovery-metadata')
inventory = [
    dict(conversation='Find article by Rob West', conversation_id='6b180718-01dc-83ea-88fd-75aab0401111',
         attachment=REPORT_SOURCE.name, availability='recovered', bytes=len(report_data),
         note='One attachment exposed by the history reader. Earlier history not exposed; not a complete lifetime inventory.'),
    dict(conversation='Research Document Updates', conversation_id='6b18c8ff-d92c-83ea-ae2c-ba689c75962f',
         attachment=ZIP_SOURCE.name, availability='recovered_related_project_attachment', bytes=len(zip_data),
         note='29 file members: index, 14 Markdown write-ups, 11 HTML copies, 3 PDFs. Same-project supplemental recovery; original-chat provenance not independently established.')]
save('ATTACHMENT-INVENTORY.csv', csv_text(inventory), 'recovery_inventory', 'Conversation history reader', version='new-recovery-metadata')

readme = '''# TurboGoost conversation file recovery

Recovery date: 2026-12-08 (America/New_York).

**This is an incomplete recovery, not a complete export of the conversation.** Files were saved directly into the local TurboGoost project folder. They have not been registered as shared ChatGPT Project Sources.

## What was recovered

- The uploaded deep research attachment from **Find article by Rob West**, preserved byte for byte as JSON. The original attachment has no extension; the archive copy uses `.json` to identify its actual format.
- `turbogoost-research-docs.zip` from **Research Document Updates**, another chat in the TurboGoost project, preserved byte for byte. Its 29 file members are also extracted without content changes: 14 Markdown research write-ups, 11 HTML copies, 3 PDFs, and an index. This bundle supplements the recovery; it does not prove recovery of the original chat's earlier attachments.
- A verbatim Markdown export of the uploaded report, embedded citation metadata, source-search records, and a portable Markdown report with ordinary source links.

## Files to use now

`current-for-project-upload/` contains the 14 available research write-ups and their index, plus the recovered portable deep research report. These are the **latest available copies in this recovery**, not verified latest versions across the entire original conversation. Research notebook, living notes, evidence ledger, and open-question originals are missing and have not been recreated.

`preserved/` retains every member of the recovered research ZIP. `originals/` retains the two source attachments. Source folders have version labels and content-hash suffixes; conflicting source names can coexist without overwriting earlier versions. No historical notebook version was exposed in this session, so none is claimed as recovered. The verbatim report remains in `exports/` alongside its supporting metadata.

## Missing originals and scope limits

`UNAVAILABLE.csv` records the five exact original file links found at the end of the deep research report and the unreconciled historical-attachments group. The standalone report's text is recoverable, but its original linked Markdown file is not. The other four linked originals are the updated research notebook, updated living notes, evidence ledger, and open questions.

The history reader returned only five recent exchanges for **Find article by Rob West**, with no older-page cursor. An earlier assistant message claims 18 file entries; neither their names nor their contents were exposed. That statement is not an independently verified inventory. Browser access to the full chat required a separate sign-in, and the available tools did not expose a shared-Project-Sources upload action. No files were invented to fill these gaps. This inventory covers every attachment exposed by the inspected chats, not every attachment ever present in the source conversation.

The recovered research ZIP's own index claims an export date of 2026-12-09, and its ZIP timestamps carry that date without a timezone. Those source values were preserved; they do not change this recovery date or establish version order. Existing research claims, dates, spelling, external links, and formatting in source files were preserved and were not revalidated. The original report contains dead sandbox links; they remain in its verbatim export for traceability. Its portable export explicitly labels those originals unavailable.

## Manifests and verification

`MANIFEST.json` and `MANIFEST.csv` enumerate payload files with byte sizes, SHA-256 hashes, provenance, version labels, and availability status. They exclude themselves and `SHA256SUMS.txt` to avoid circular hashes. `SHA256SUMS.txt` also covers the manifests. Duplicate copies are intentional: original attachment, preserved extraction, and upload-ready copy are separate roles, not separate historical revisions. ZIP integrity and payload hashes were verified after packaging.

To finish the full historical archive, supply the missing original attachments from **Find article by Rob West**. The current archive can be extended without replacing recovered source versions.
'''
save('README.md', readme, 'recovery_readme', 'Generated recovery documentation', version='new-recovery-metadata')

manifest = dict(schema_version=1, recovery_date='2026-12-08', timezone='America/New_York',
                source_conversation_id='6b180718-01dc-83ea-88fd-75aab0401111',
                completeness='incomplete_original_history_not_fully_exposed',
                shared_project_sources_upload='not_performed', recovered_source_attachments=2,
                recovered_archive_members=29, missing_named_originals=len(missing)-1,
                historical_version_recovery='No individual historical versions exposed; cannot inventory them.',
                manifest_excludes=['MANIFEST.json', 'MANIFEST.csv', 'SHA256SUMS.txt'], files=records)
(ROOT / 'MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
fields = ['path', 'bytes', 'sha256', 'kind', 'source', 'original_name', 'status', 'version', 'note']
(ROOT / 'MANIFEST.csv').write_text(csv_text([{k:r.get(k, '') for k in fields} for r in records]), encoding='utf-8', newline='')
all_files = sorted(p for p in ROOT.rglob('*') if p.is_file())
(ROOT / 'SHA256SUMS.txt').write_text(''.join(f'{digest(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}\n' for p in all_files), encoding='utf-8')

out = BASE / 'TurboGoost-available-files-2026-12-08.zip'
with zipfile.ZipFile(out, 'x', compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(ROOT.rglob('*')):
        if p.is_file():
            z.write(p, p.relative_to(ROOT).as_posix())
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(set(z.namelist()))
    for record in records:
        data = z.read(record['path'])
        assert len(data) == record['bytes'] and digest(data) == record['sha256']
    for line in z.read('SHA256SUMS.txt').decode().splitlines():
        expected, name = line.split('  ', 1)
        assert digest(z.read(name)) == expected
print(json.dumps(dict(zip=str(out), bytes=out.stat().st_size, zip_sha256=digest(out.read_bytes()),
                      archive_files=len(z.namelist()), payload_files=len(records), source_attachments=2,
                      recovered_archive_members=29, current_files=len(list((ROOT/'current-for-project-upload').rglob('*.md'))),
                      missing_named_originals=len(missing)-1, verified=True), indent=2))
