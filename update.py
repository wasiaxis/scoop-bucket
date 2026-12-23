# Points the manifest at the newest LimitRelay release.
import hashlib, json, re, urllib.request
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "bucket"}), timeout=60).read()
v = json.loads(get("https://api.github.com/repos/wasiaxis/limitrelay/releases/latest"))["tag_name"].lstrip("v")
assert re.fullmatch(r"\d+\.\d+\.\d+", v)
url = f"https://github.com/wasiaxis/limitrelay/archive/refs/tags/v{v}.tar.gz"
p = "bucket/limitrelay.json"
m = json.load(open(p))
if m["version"] != v:
    m.update(version=v, url=url, hash=hashlib.sha256(get(url)).hexdigest(), extract_dir=f"limitrelay-{v}")
    open(p, "w").write(json.dumps(m, indent=2) + "\n")
