"""Measure dictionary coverage and list hard-coded text for manual review."""
import json, re, sys
from pathlib import Path
www = Path(sys.argv[1])/'trunk/user/www'
def keys(path):
    return {k: v for line in path.read_text().splitlines()
            for k, sep, v in [line.partition('=')] if sep and v.strip()}
english = keys(www/'dict/EN.footer')
viet = keys(www/'dict/VI.footer')
assert english.keys()==viet.keys()
labels = {k:v for k,v in english.items() if not k.startswith('MR_UI_')}
vi = keys(Path(__file__).resolve().parents[1]/'src/vi.txt')
done = labels.keys() & vi.keys()
review = {}
for page in (www/'n56u_ribbon_fixed').rglob('*'):
    if page.suffix.lower() not in ('.asp','.html','.htm','.js'):
        continue
    lines = page.read_text(errors='replace').splitlines()
    hits = [i for i,line in enumerate(lines,1)
            if re.search(r'(?:>\s*|(?:alert|confirm)\s*\(\s*["\x27])[A-Za-z]+ [A-Za-z]+',line)]
    if hits:
        review[str(page.relative_to(www))] = hits
print(json.dumps(dict(keys=len(labels),overrides=len(done),
    override_percent=round(100*len(done)/len(labels),2),
    untranslated_candidates=sorted(labels.keys()-done),review_lines=review),indent=2))
