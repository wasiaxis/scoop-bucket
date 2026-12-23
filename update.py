# Points the manifest at the newest LimitRelay release.
import hashlib, json, re, urllib.request
def get(url): return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "bucket"}), timeout=60).read()
sums = get("https://github.com/wasiaxis/limitrelay/releases/latest/download/SHA256SUMS").decode()
v = re.search(r"limitrelay-(\d+\.\d+\.\d+)\.tar\.gz", sums).group(1)
url = f"https://github.com/wasiaxis/limitrelay/archive/refs/tags/v{v}.tar.gz"
p = "bucket/limitrelay.json"
m = json.load(open(p))
if m["version"] != v:
    m.update(version=v, url=url, hash=hashlib.sha256(get(url)).hexdigest(), extract_dir=f"limitrelay-{v}")
    open(p, "w").write(json.dumps(m, indent=2) + "\n")
