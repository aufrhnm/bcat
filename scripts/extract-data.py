"""Rebuild the full-text search index from the book's own EN + VI texts.
Writes src/data/search-index.json. Run from the astro/ directory."""
import re, json, unicodedata, pathlib
base = pathlib.Path(__file__).resolve().parent.parent
proj = pathlib.Path.home()/"workspace/goals/website-giao-ly-baltimore"
refs = pathlib.Path.home()/"workspace/custom-skills/midori_trad_cat/references"

def norm(t):
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return t.replace('đ','d')
EN_STOP = set("the and for are but not you all any can had her was one our out day get has him his how man new now old see way who did its let put say she too use dad mom that this with from have were been being will would shall should there here when what which their them then than into upon about after before also".split())
VI_STOP = set("cua va la trong cac nhung mot cai thi ma de den voi khi nay cung nhu neu thi la khong co duoc nay nguoi chung ta cac ban ay ong ba toi anh chi em minh voi lai cung rat rat nhieu".split())
def clean(text):
    text = re.sub(r'```.*?```', ' ', text, flags=re.S)
    text = re.sub(r'[#>*_`\[\]()|]', ' ', text)
    text = re.sub(r'https?://\S+', ' ', text)
    return text
def words(text, stop):
    out = set()
    for w in re.findall(r"[a-zà-ỹâăêôơưđ]+", norm(clean(text))):
        if len(w) >= 3 and w not in stop:
            out.add(w)
    return sorted(out)
def parse_lessons(path, pat):
    txt = pathlib.Path(path).read_text(encoding='utf-8')
    parts = re.split(pat, txt)
    res = {}
    for i in range(1, len(parts)-1, 2):
        # Drop the remainder of the header line (title + backtick gloss).
        body = parts[i+1]
        if '\n' in body:
            body = body.split('\n', 1)[1]
        res[int(parts[i])] = body
    return res

VI_FILES = {
 'B2A': refs/'GLBaltimore3-B2A-KinhTinKinh.md',
 'B2B': refs/'GLBaltimore3-B2B-KinhTinKinh.md',
 'B3': refs/'GLBaltimore3-B3-CacDieuRan.md',
 'B4A': refs/'GLBaltimore3-B4A-CacBiTich.md',
 'B4B': refs/'GLBaltimore3-B4B-CacBiTich.md',
}
EN_FILES = {k: proj/'sources/en'/f'{k}.md' for k in ['B2A','B2B','B3','B4A','B4B']}
index = {}
for k in ['B2A','B2B','B3','B4A','B4B']:
    for n, body in parse_lessons(VI_FILES[k], r'## Bài (\d+):').items():
        index.setdefault(n, {})['vi'] = words(body, VI_STOP)
    for n, body in parse_lessons(EN_FILES[k], r'## Lesson (\d+):').items():
        index.setdefault(n, {})['en'] = words(body, EN_STOP)
def parse_app(path):
    txt = pathlib.Path(path).read_text(encoding='utf-8')
    heads = list(re.finditer(r'^## (.+)$', txt, flags=re.M))
    out = {}
    for i, h in enumerate(heads):
        out[h.group(1)] = txt[h.end():heads[i+1].start() if i+1 < len(heads) else len(txt)]
    return out
vi_app = parse_app(refs/'GLBaltimore3-B5-PHULUC.md')
en_app = parse_app(proj/'sources/en/B5.md')
def pick(sections, skip):
    return [b for t, b in sections.items() if skip not in norm(t)]
vi_bodies = pick(vi_app, 'muc luc theo thu tu chu cai')
en_bodies = pick(en_app, 'alphabetical index')
for i, (vb, eb) in enumerate(zip(vi_bodies, en_bodies), 1):
    key = f'A{i}' if i < 3 else 'A4'
    index[key] = {'vi': words(vb, VI_STOP), 'en': words(eb, EN_STOP)}
index['A3'] = {'vi': [], 'en': []}  # alphabetical index: title-only (indexing it would match everything)
out = {str(k): {'en': ' '.join(v.get('en', [])), 'vi': ' '.join(v.get('vi', []))} for k, v in sorted(index.items(), key=lambda kv: str(kv[0]))}
p = base/'src/data/search-index.json'
p.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print("search-index.json:", p.stat().st_size, "bytes | entries:", len(out))
