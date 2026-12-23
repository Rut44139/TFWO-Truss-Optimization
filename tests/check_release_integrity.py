"""Check current file digests, archive integrity and run membership. Standard library only."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / 'results' / 'reference_results'
manifest = json.loads((REF / 'reference_manifest.json').read_text())


def check_digest(file, expected):
    actual = hashlib.sha256(file.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"SHA-256 mismatch for {file.relative_to(ROOT)}")


for key in ('numeric_source_file_hashes', 'verification_file_hashes'):
    files = manifest[key]
    for name, digest in files.items():
        check_digest(ROOT / name, digest)
    print(f"PASS {len(files)} files in {key}")

archive = REF / 'full_20_seed_MATLAB_run_data.zip'
check_digest(archive, manifest['public_zip_sha256'])
expected = set()
for tag in ('10','25','200','72'):
    expected.add(f'truss{tag}_repeated_summary.csv')
    for seed in range(1, 21):
        for suffix in ('.mat', '_areas.csv', '_history.csv'):
            expected.add(f'truss{tag}_seed{seed}{suffix}')
with ZipFile(archive) as z:
    if len(z.namelist()) != len(expected) or set(z.namelist()) != expected or z.testzip():
        raise ValueError("The archived run data are incomplete or corrupt")
print("PASS public ZIP digest and all 244 members including 80 MAT files")
