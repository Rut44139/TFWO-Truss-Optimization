"""Check SHA256 integrity of numeric source and archived author-run outputs.
Run in repository root: python tests/check_release_integrity.py
Standard-library only; unlike the FE tests, does not require NumPy.
"""
from pathlib import Path
import hashlib, json, zipfile
ROOT=Path(__file__).resolve().parents[1]
REF=ROOT/'results'/'reference_results'
manifest=json.loads((REF/'reference_manifest.json').read_text())
for name,expected in manifest['numeric_source_file_hashes'].items():
    actual=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
    assert actual==expected, f'Source hash mismatch: {name}'
print(f"PASS {len(manifest['numeric_source_file_hashes'])} numerical-source SHA256 checks")
with zipfile.ZipFile(REF/'full_20_seed_MATLAB_run_data.zip') as z:
    names=z.namelist()
    mats=[n for n in names if n.endswith('.mat')]
    for tag in ('10','25','200','72'):
        selected=[n for n in mats if Path(n).name.startswith(f'truss{tag}_seed')]
        assert len(selected)==20,(tag,len(selected))
print(f'PASS author MATLAB run archive: {len(mats)} .mat files (20 per benchmark)')
for tag in ('10','25','200','72'):
    assert (REF/f'best_areas_truss{tag}.csv').is_file()
    assert (REF/f'best_history_truss{tag}.csv').is_file()
print('PASS selected best-design areas and histories exist')
print('Archive source SHA256 recorded in manifest:',manifest['source_archive_sha256'])
print('If original generated.rar is available, independently compare its SHA256 to this value.')
