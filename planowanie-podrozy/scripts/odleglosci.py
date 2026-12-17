#!/usr/bin/env python3
"""Odległości od bazy (noclegu) do listy adresów: geokodowanie OSM Nominatim (bez klucza, 1 zapytanie/s),
odległość w linii prostej i szacunek pieszy (× 1,3). Wynik zaokrąglony do 0,1 km.

Użycie:
  narzedzia/odleglosci.py "Rua Augusta 100, Lisboa" adresy.txt        # jeden adres na linię: "Nazwa | adres"
  narzedzia/odleglosci.py "Rua Augusta 100, Lisboa" --jedzenie plany/X/badania/jedzenie.md   # z tabel pliku jedzenia
Wypisuje TSV: nazwa, adres, km w linii prostej, km pieszo (szac.), źródło geokodu. Pamięć podręczna w ~/.cache/planowanie-podrozy-geokod.json."""
import json, math, os, re, sys, time, urllib.parse, urllib.request

UA = "planowanie-podrozy-odleglosci/1.0 (github.com/adahyto/skills)"
CACHE = os.path.expanduser("~/.cache/planowanie-podrozy-geokod.json")

def load_cache():
    try: return json.load(open(CACHE))
    except Exception: return {}

def save_cache(c):
    os.makedirs(os.path.dirname(CACHE), exist_ok=True); json.dump(c, open(CACHE, "w"), ensure_ascii=False, indent=0)

def geokod(adres, cache):
    if adres in cache: return cache[adres]
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": adres, "format": "json", "limit": 1})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    time.sleep(1.1)
    try:
        with urllib.request.urlopen(req, timeout=30) as r: d = json.load(r)
    except Exception as e:
        d = []
    res = (float(d[0]["lat"]), float(d[0]["lon"]), d[0].get("display_name", "")) if d else None
    cache[adres] = res; save_cache(cache); return res

def hav(a, b):
    R = 6371.0; la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*R*math.asin(math.sqrt(h))

def z_jedzenia(path, miasto):
    """Wiersze tabel: pierwsza komórka „[Nazwa](link), Adres” albo „Nazwa, Adres”."""
    out = []
    for line in open(path):
        if not line.startswith("| [") and not re.match(r"^\| [A-Z'ŁŚŻ]", line): continue
        if line.startswith("| Miejsce") or line.startswith("|---"): continue
        cell = line.split(" | ")[0].lstrip("| ").strip()
        m = re.match(r"\[([^\]]+)\]\([^)]*\),\s*(.+)", cell) or re.match(r"([^,]+),\s*(.+)", cell)
        if not m: continue
        nazwa, adres = m.group(1).strip(), m.group(2).strip()
        out.append((nazwa, f"{adres}, {miasto}"))
    return out

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    baza = sys.argv[1]; cache = load_cache()
    miasto = baza.split(",")[-1].strip()
    if sys.argv[2] == "--jedzenie": lista = z_jedzenia(sys.argv[3], miasto)
    else:
        lista = []
        for l in open(sys.argv[2]):
            if "|" in l: n, a = l.split("|", 1); lista.append((n.strip(), a.strip()))
    b = geokod(baza, cache)
    if not b: sys.exit(f"Nie znaleziono bazy: {baza}")
    print(f"# baza: {baza} → {b[0]:.5f}, {b[1]:.5f} ({b[2]})", file=sys.stderr)
    print("nazwa\tadres\tkm_prosto\tkm_pieszo\tgeokod")
    for n, a in lista:
        g = geokod(a, cache)
        if not g: print(f"{n}\t{a}\t\t\tNIE ZNALEZIONO"); continue
        d = hav(b, g)
        print(f"{n}\t{a}\t{d:.1f}\t{d*1.3:.1f}\t{g[2][:60]}")

if __name__ == "__main__": main()
