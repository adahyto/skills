#!/usr/bin/env python3
"""Kurs średni NBP dla waluty (bez klucza). Użycie: narzedzia/kurs.py EUR [kwota]"""
import json, sys, urllib.request

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    kod = sys.argv[1].upper()
    kwota = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    url = f"https://api.nbp.pl/api/exchangerates/rates/a/{kod}/?format=json"
    with urllib.request.urlopen(url, timeout=20) as r:
        d = json.load(r)
    r0 = d["rates"][0]
    print(f"1 {kod} = {r0['mid']:.4f} PLN (NBP tabela {r0['no']}, {r0['effectiveDate']})")
    if kwota != 1.0:
        print(f"{kwota:g} {kod} = {kwota * r0['mid']:.2f} PLN")

if __name__ == "__main__":
    main()
