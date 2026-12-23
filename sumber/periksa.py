#!/usr/bin/env python3
"""Menghitung ulang kunci tanpa memakai kode pembuatnya."""
import json, re, math, pathlib, sys
bank = json.loads((pathlib.Path(__file__).parent.parent / "bank.json").read_text())
salah, diperiksa = [], 0
def n(s): return [int(x.replace(".", "")) for x in re.findall(r"\d[\d.]*\d|\d", s)]
def harap(s):
    t = s["teks"]; a = n(t)
    if s["tes"] == "cerita":
        if "per jam" in t: return a[0] * a[1]
        if "kardus memuat" in t: return a[0] // a[1]
        if "diskon" in t: return a[0] * (100 - a[1]) // 100
        if "kembaliannya" in t: return a[2] - a[0] * a[1]
        if "pekerja menyelesaikan" in t: return a[0] * a[1] // a[2]
        if "cacat" in t: return a[0] - a[0] * a[1] // 100
        if "kali jalan" in t: return math.ceil(a[0] / a[1])
        if "rata-ratanya" in t: return sum(a[1:]) // 4
        if "Stok awal" in t: return a[0] - a[1] + a[2]
        if "Perbandingan" in t: return a[2] // a[0] * a[1]
        raise ValueError(t)
    if s["tes"] == "ketelitian":
        if t.startswith("Ada berapa"): d, isi = t.split("angka ")[1].split(" pada deretan ini?\n"); return isi.count(d)
        return t.split("dengan  ")[1].rstrip(" ?")
def bangun(f):
    mx, my = min(b["x"] for b in f), min(b["y"] for b in f)
    return frozenset(((b["x"]-mx)//20, (b["y"]-my)//20) for b in f)
def rapat(c):
    mx, my = min(x for x, _ in c), min(y for _, y in c)
    return frozenset((x-mx, y-my) for x, y in c)
for s in bank["soal"]:
    if s["tes"] in ("cerita", "ketelitian"):
        diperiksa += 1
        h = harap(s); j = s["pilihan"][s["kunci"]]
        nilai = j if isinstance(h, str) else n(j)[0]
        if nilai != h or s["pilihan"].count(j) != 1: salah.append((s["id"], s["teks"], j, h))
    if s["tes"] == "spasial":
        diperiksa += 1
        c = bangun(s["gambar"]["urutan"][0]); putaran = {c}
        for _ in range(3):
            c = rapat([(-y, x) for x, y in c]); putaran.add(c)
        cocok = [i for i, f in enumerate(s["gambar"]["pilihan"]) if bangun(f) in putaran]
        if cocok != [s["kunci"]]: salah.append((s["id"], cocok))
print(diperiksa, "diperiksa,", len(salah), "salah"); print(*salah[:10], sep="\n"); sys.exit(bool(salah))
