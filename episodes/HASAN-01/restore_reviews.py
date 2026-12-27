from pathlib import Path
import hashlib, json, shutil
root = Path(__file__).resolve().parent
for item in json.loads((root / 'review/REVIEW-PARTS.json').read_text()):
    out = root / item['path']
    tmp = out.with_suffix('.tmp')
    with tmp.open('wb') as dest:
        for name in item['parts']:
            with (root / name).open('rb') as src:
                shutil.copyfileobj(src, dest)
    digest = hashlib.sha256(tmp.read_bytes()).hexdigest()
    if digest != item['sha256'] or tmp.stat().st_size != item['size_bytes']:
        tmp.unlink()
        raise RuntimeError(f'Integrity check failed: {out}')
    tmp.replace(out)
    print(f'Restored {out.relative_to(root)}: {out.stat().st_size} bytes, SHA-256 verified')
