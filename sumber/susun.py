#!/usr/bin/env python3
"""Menyusun bank.json. Acak bernilai tetap, jadi hasilnya sama tiap dijalankan.
ID Soal permanen: tambah soal di akhir daftar; soal yang keliru diberi "retired", jangan dihapus."""
import json, random, pathlib

SUMBER = pathlib.Path(__file__).parent
R = random.Random(2026)
soal = []

def tambah(tes, awalan, teks, benar, salah, bahas, gambar=None):
    n = sum(s["tes"] == tes for s in soal) + 1
    s = {"id": f"{awalan}{n:03}", "tes": tes, "teks": teks, "pilihan": [str(benar)] + [str(x) for x in salah], "kunci": 0, "bahas": bahas}
    if gambar: s["gambar"] = gambar
    soal.append(s)

def baris(nama):
    return [l.split("|") for l in (SUMBER / nama).read_text().splitlines() if l.strip()]

# ---------- verbal (150) ----------
for k, b, *s in baris("sinonim.txt"):
    tambah("verbal", "v", f"Persamaan kata {k} adalah …", b, s, f"{k} artinya {b}.\nPilihan lain artinya berbeda.")
for k, b, *s in baris("antonim.txt"):
    tambah("verbal", "v", f"Lawan kata {k} adalah …", b, s, f"Lawan dari {k.lower()} adalah {b}.")
for a, b, c, d, s1, s2, s3, hub in baris("analogi.txt"):
    tambah("verbal", "v", f"{a} : {b} = {c} : …", d, [s1, s2, s3],
           f"Hubungannya: {hub}.\n{a} → {b}\nmaka {c} → {d}")

# ---------- matematika cerita (80) ----------
def rp(n): return "Rp" + f"{n:,}".replace(",", ".")
def lain(b, langkah):
    s = []
    for x in (b + langkah, b - langkah, b + 2 * langkah, b + 3 * langkah, b - 2 * langkah):
        if x > 0 and x != b and x not in s: s.append(x)
    return s[:3]

def c_produksi():
    a, j = R.randrange(20, 95, 5), R.randrange(4, 10)
    return (f"Satu mesin membuat {a} botol per jam. Berapa botol dalam {j} jam?", a*j, a, f"Tiap jam {a} botol.\n{a} × {j} = {a*j}")
def c_kardus():
    isi, k = R.choice([12, 24, 36, 48]), R.randrange(6, 30)
    return (f"Ada {isi*k} kaleng. Satu kardus memuat {isi} kaleng. Berapa kardus diperlukan?", k, 1, (f"10 kardus = {isi*10} kaleng\n{k//10*10} kardus = {k//10*10*isi}\nSisa {isi*k} − {k//10*10*isi} = {k%10*isi}, yaitu {k%10} kardus\n{k//10*10} + {k%10} = {k}" if k >= 10 else f"1 kardus = {isi}\n{k} kardus = {k} × {isi} = {k*isi}"))
def c_diskon():
    h, d = R.randrange(4, 40) * 10000, R.choice([10, 20, 30, 40])
    s = h // 10; b = h - s * d // 10
    return (f"Harga sepatu {rp(h)}, diskon {d}%. Berapa yang dibayar?", rp(b), [rp(x) for x in lain(b, s)], f"10% = {rp(s)} (buang satu nol)\n{d}% = {d//10} × {rp(s)} = {rp(s*d//10)}\n{rp(h)} − {rp(s*d//10)} = {rp(b)}")
def c_kembali():
    h, n = R.choice([2500, 3500, 4500, 6000, 7500, 12500]), R.randrange(2, 8)
    t = h * n; u = 50000 if t < 50000 else 100000
    return (f"Membeli {n} barang seharga {rp(h)} per barang, dibayar {rp(u)}. Berapa kembaliannya?", rp(u-t), [rp(x) for x in lain(u-t, 500)], f"{n} × {rp(h)} = {rp(t)}\n{rp(u)} − {rp(t)} = {rp(u-t)}")
def c_pekerja():
    a, h, k = R.choice([(4, 6, 8), (6, 8, 12), (5, 12, 10), (8, 9, 12), (10, 6, 15), (3, 20, 5), (12, 5, 20), (9, 8, 6), (4, 15, 6), (6, 10, 4)])
    b = a*h//k
    return (f"{a} pekerja menyelesaikan pesanan dalam {h} hari. Berapa hari jika dikerjakan {k} pekerja?", b, 1, f"Total kerja: {a} × {h} = {a*h} hari-orang\nDibagi {k} pekerja: {a*h} : {k} = {b}")
def c_cacat():
    t, p = R.randrange(2, 20) * 100, R.choice([2, 3, 4, 5, 6, 8])
    b = t - t*p//100
    return (f"Dari {t} produk, {p}% cacat. Berapa produk yang baik?", b, t//100, f"1% = {t//100}\n{p}% = {t*p//100} cacat\n{t} − {t*p//100} = {b}")
def c_truk():
    m, n = R.choice([40, 60, 80, 120, 150]), R.randrange(4, 15); sisa = R.randrange(5, m-5)
    total = m*n + sisa; b = n+1
    return (f"{total} dus dikirim dengan truk berkapasitas {m} dus. Paling sedikit berapa kali jalan?", b, 1, f"{m} × {n} = {m*n}\nMasih sisa {sisa} dus, perlu 1 kali jalan lagi\n{n} + 1 = {b}")
def c_rata():
    m = R.randrange(20, 90); d = R.sample([-6, -4, -2, 0, 2, 4, 6], 3)
    a = [m+d[0], m+d[1], m+d[2], m-sum(d)]
    return (f"Barang keluar 4 hari: {', '.join(map(str, a))}. Berapa rata-ratanya?", m, 1, f"Jumlahkan: {' + '.join(map(str, a))} = {sum(a)}\n{sum(a)} : 4 = {m} (belah dua dua kali)")
def c_stok():
    a, k, m = R.randrange(200, 900, 10), R.randrange(40, 180, 5), R.randrange(30, 150, 5)
    b = a - k + m
    return (f"Stok awal {a} unit. Keluar {k} unit, lalu masuk {m} unit. Berapa stok sekarang?", b, 5, f"Keluar berarti kurang: {a} − {k} = {a-k}\nMasuk berarti tambah: {a-k} + {m} = {b}")
def c_banding():
    x, y = R.choice([(2, 3), (3, 4), (3, 5), (4, 5), (5, 7)]); n = R.randrange(4, 15)
    return (f"Perbandingan pekerja pria dan wanita {x}:{y}. Jika pria {x*n} orang, berapa wanita?", y*n, y, f"Pria {x} bagian = {x*n} orang\n1 bagian = {x*n} : {x} = {n}\nWanita {y} bagian = {y} × {n} = {y*n}")

teks_ada = set()
for buat in [c_produksi, c_kardus, c_diskon, c_kembali, c_pekerja, c_cacat, c_truk, c_rata, c_stok, c_banding]:
    jadi = 0
    while jadi < 8:
        teks, benar, pengecoh, bahas = buat()
        if teks in teks_ada: continue
        teks_ada.add(teks); jadi += 1
        tambah("cerita", "c", teks, benar, pengecoh if isinstance(pengecoh, list) else lain(benar, pengecoh), bahas)

# ---------- ketelitian (60) ----------
HURUF = "ABDEFGHKMNPRSTVXYZ"
def kode():
    return f"{R.randrange(10,100)}{R.choice(HURUF)}{R.randrange(10,100)}-{R.choice(HURUF)}{R.choice(HURUF)}{R.randrange(10)}"
def ubah(s):
    while True:
        a = list(s); i = R.randrange(len(a)-1)
        if R.random() < .5 and a[i] != a[i+1] and "-" not in (a[i], a[i+1]):
            a[i], a[i+1] = a[i+1], a[i]
        elif a[i].isdigit(): a[i] = R.choice({"0":"68","1":"7","3":"8","5":"6","6":"85","7":"1","8":"36","9":"4"}.get(a[i], "38"))
        elif a[i] != "-": a[i] = R.choice(HURUF)
        t = "".join(a)
        if t != s: return t
def pengecoh(s, buat):
    hasil = []
    while len(hasil) < 3:
        t = buat(s)
        if t != s and t not in hasil: hasil.append(t)
    return hasil
for _ in range(30):
    s = kode(); kiri, kanan = s.split("-")
    tambah("ketelitian", "t", f"Mana yang sama persis dengan  {s} ?", s, pengecoh(s, ubah),
           f'Jangan baca sekaligus, potong dua.\nCek "{kiri}" dulu, coret pilihan yang beda.\nBaru cek "{kanan}".')
NAMA = ["Andriyanto","Budiman","Cahyaningrum","Darmawan","Ekawati","Firmansyah","Gunawan","Handayani","Indrawati","Kurniawan","Lestari","Mulyadi","Nugraheni","Oktaviani","Prasetyo","Rahmawati","Setiawan","Trisnawati","Wulandari","Yuliantoro"]
def ubah_nama(s):
    a = list(s); i = R.randrange(1, len(a)-1); c = R.randrange(3)
    if c == 0: a[i], a[i+1] = a[i+1], a[i]
    elif c == 1: del a[i]
    else: a.insert(i, a[i])
    return "".join(a)
for n in R.sample(NAMA, 15):
    s = f"{n} {R.choice(HURUF)}{R.choice(HURUF)}"
    nama, inisial = s.split()
    tambah("ketelitian", "t", f"Mana yang sama persis dengan  {s} ?", s, [f"{x} {inisial}" for x in pengecoh(nama, ubah_nama)],
           "Eja per suku kata, jangan dibaca sebagai satu kata.\nPerhatikan huruf yang hilang, dobel, atau tertukar.")
for _ in range(15):
    d = str(R.randrange(10)); n = R.randrange(3, 8)
    a = [R.choice([x for x in "0123456789" if x != d]) for _ in range(20-n)] + [d]*n
    R.shuffle(a)
    kel = ["".join(a[i:i+5]) for i in range(0, 20, 5)]
    tambah("ketelitian", "t", f"Ada berapa angka {d} pada deretan ini?\n{' '.join(kel)}", n, [n+1, n-1, n+2],
           "Hitung per kelompok, lalu jumlahkan:\n" + " + ".join(str(k.count(d)) for k in kel) + f" = {n}")

# ---------- logika gambar (150) ----------
def b(j, x=50, y=50, s=60, isi=False, putar=0): return {"j": j, "x": x, "y": y, "s": s, "isi": isi, "putar": putar % 360}
BENTUK = ["lingkaran", "persegi", "segitiga", "bintang", "segilima", "tambah"]
NAMA_B = {"lingkaran":"lingkaran","persegi":"persegi","segitiga":"segitiga","bintang":"bintang","segilima":"segilima","tambah":"tanda tambah"}
ada = set()
def logika(teks, urutan, benar, salah, bahas):
    kunci = json.dumps([urutan, benar], sort_keys=True)
    pil = [benar] + salah
    if kunci in ada or len({json.dumps(sorted(map(json.dumps, f))) for f in pil}) != 4: return False
    ada.add(kunci)
    tambah("logika", "g", teks, "A", ["B", "C", "D"], bahas, {"urutan": urutan + [[]], "pilihan": pil})
    return True
def isi_sampai(n, buat):
    jadi = 0
    while jadi < n:
        if buat(): jadi += 1
LANJUT = "Gambar mana yang melanjutkan urutan?"
def l_panah():
    awal, st, arah = R.randrange(8)*45, R.choice([45, 90, 135]), R.choice([1, -1])
    bentuk = R.choice(["panah", "segitiga"])
    f = lambda i: [b(bentuk, s=64, isi=bentuk == "panah", putar=awal + arah*st*i)] + ([b("lingkaran", 50, 50, 10, True)] if bentuk == "segitiga" else [])
    if bentuk == "segitiga" and st % 120 == 0: return False
    if bentuk == "segitiga":  # titik di puncak supaya arahnya jelas
        import math
        def f(i):
            a = math.radians(awal + arah*st*i)
            return [b("segitiga", s=64, putar=awal + arah*st*i), b("lingkaran", round(50 + 20*math.sin(a)), round(50 - 20*math.cos(a)), 10, True)]
    benar = f(4)
    salah = [f(4 + k) for k in R.sample([-2, -1, 1, 2], 4)]
    salah = [x for x in {json.dumps(x): x for x in salah if x != benar}.values()][:3]
    if len(salah) < 3: return False
    ke = "kanan (searah jarum jam)" if arah > 0 else "kiri (berlawanan jarum jam)"
    return logika(LANJUT, [f(i) for i in range(4)], benar, salah, f"Lihat ke mana ujungnya menunjuk.\nTiap langkah berputar {st}° ke {ke}.\nPutar gambar ke-4 sekali lagi.")
POS = [(25,25),(50,25),(75,25),(25,50),(50,50),(75,50),(25,75),(50,75),(75,75)]
def l_jumlah():
    j, awal, d, isi = R.choice(BENTUK), R.randrange(1, 4), R.choice([1, 2, -1, -2]), R.random() < .5
    if d < 0: awal = R.randrange(1, 3) - 4*d
    n = [awal + d*i for i in range(5)]
    if min(n) < 1 or max(n) > 9: return False
    f = lambda k, bt=j, fi=isi: [b(bt, *POS[i], 18, fi) for i in range(k)]
    cal = [k for k in (n[4]+1, n[4]-1, n[4]+2, n[4]-2) if 1 <= k <= 9]
    salah = [f(cal[0]), f(cal[1]), f(n[4], R.choice([x for x in BENTUK if x != j]))]
    return logika(LANJUT, [f(k) for k in n[:4]], f(n[4]), salah,
                  f"Hitung jumlah {NAMA_B[j]}: {', '.join(map(str, n[:4]))}.\nTiap langkah {'bertambah' if d > 0 else 'berkurang'} {abs(d)}.\nBerikutnya {n[4]}.")
def l_siklus():
    tiga = R.sample(BENTUK, 3); mulai = R.randrange(2)
    f = lambda i: [b(tiga[i % 3], isi=(i + mulai) % 2 == 1)]
    benar = f(5)
    lawan = [b(benar[0]["j"], isi=not benar[0]["isi"])]
    salah = [lawan] + [[b(x, isi=benar[0]["isi"])] for x in tiga if x != benar[0]["j"]]
    return logika(LANJUT, [f(i) for i in range(5)], benar, salah,
                  f"Cek bentuk dan warna satu per satu.\nBentuk berulang tiap 3: {', '.join(NAMA_B[x] for x in tiga)}.\nWarna selang-seling isi dan kosong.\nJadi {NAMA_B[benar[0]['j']]} {'isi' if benar[0]['isi'] else 'kosong'}.")
KELILING = [(20,20),(50,20),(80,20),(80,50),(80,80),(50,80),(20,80),(20,50)]
def l_titik():
    j, awal, st, arah = R.choice(["lingkaran","persegi","segitiga","bintang"]), R.randrange(8), R.choice([1, 2, 3]), R.choice([1, -1])
    f = lambda i: [b("persegi", s=84), b(j, *KELILING[(awal + arah*st*i) % 8], 16, True)]
    p = (awal + arah*st*4) % 8
    salah = [[b("persegi", s=84), b(j, *KELILING[(p + k) % 8], 16, True)] for k in R.sample([1, -1, 2, -2, 4], 3)]
    return logika(LANJUT, [f(i) for i in range(4)], f(4), salah,
                  f"Ikuti satu benda kecil saja.\nIa berjalan {st} tempat {'searah' if arah > 0 else 'berlawanan'} jarum jam.\n(1 tempat = dari sudut ke tengah sisi)")
isi_sampai(40, l_panah); isi_sampai(40, l_jumlah); isi_sampai(40, l_siklus); isi_sampai(30, l_titik)

# ---------- spasial (60) ----------
def norm(c):
    mx, my = min(x for x, _ in c), min(y for _, y in c)
    return tuple(sorted((x - mx, y - my) for x, y in c))
def putar(c): return norm([(-y, x) for x, y in c])
def cermin(c): return norm([(-x, y) for x, y in c])
def semua_putaran(c):
    h = [norm(c)]
    for _ in range(3): h.append(putar(h[-1]))
    return h
def acak_bangun(n):
    c = {(0, 0)}
    while len(c) < n:
        x, y = R.choice(sorted(c)); dx, dy = R.choice([(1,0),(-1,0),(0,1),(0,-1)])
        t = norm(list(c | {(x+dx, y+dy)}))
        if max(max(p) for p in t) <= 3: c = c | {(x+dx, y+dy)}
    return norm(list(c))
def figur(c):
    w, h = max(x for x, _ in c) + 1, max(y for _, y in c) + 1
    return [b("persegi", 50 - (w-1)*10 + x*20, 50 - (h-1)*10 + y*20, 19, True) for x, y in c]
dipakai = set()
def spasial():
    c = acak_bangun(R.choice([5, 6, 7]))
    p, m = semua_putaran(c), semua_putaran(cermin(c))
    if len(set(p)) != 4 or set(p) & set(m) or min(p + m) in dipakai: return False
    # bangun mirip (satu kotak dipindah) sebagai pengecoh bersama cerminnya
    mirip = []
    for buang in c:
        sisa = [x for x in c if x != buang]
        for x, y in sisa:
            for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                baru = (x+dx, y+dy)
                if baru in c: continue
                t = norm(sisa + [baru])
                u = {t[0]}
                while True:
                    tambahan = {a for a in t if any(abs(a[0]-v[0]) + abs(a[1]-v[1]) == 1 for v in u)} - u
                    if not tambahan: break
                    u |= tambahan
                q, n = semua_putaran(t), semua_putaran(cermin(t))
                if len(u) == len(t) and max(max(a) for a in t) <= 3 and len(set(q)) == 4 and not set(q) & set(n) and not set(q + n) & set(p + m):
                    mirip.append(t)
    if not mirip: return False
    q = R.choice(sorted(mirip))
    dipakai.add(min(p + m))
    k = R.randrange(1, 4)
    tambah("spasial", "s", "Mana yang merupakan bangun ini jika diputar?", "A", ["B", "C", "D"],
           f"Putar bangun asal {k*90}° ke kanan.\n1. Pilih satu kotak yang paling menonjol.\n2. Ikuti ke mana ia pindah: atas → kanan → bawah → kiri.\n3. Cocokkan kotak lainnya. Kalau terbalik seperti di cermin, coret.",
           {"urutan": [figur(c)], "pilihan": [figur(p[k]), figur(R.choice(m)), figur(R.choice(semua_putaran(q))), figur(R.choice(semua_putaran(cermin(q))))]})
    return True
isi_sampai(60, spasial)

# ---------- definisi tes ----------
def pilihan(i, nama, sumber, soal_, detik, penjelasan, instruksi):
    return {"id": i, "nama": nama, "bentuk": "pilihan", "sumber": sumber, "soal": soal_, "detik": detik, "baik": 75, "cukup": 50, "penjelasan": penjelasan, "instruksi": instruksi}
PILIH = "Pilih satu jawaban yang paling tepat. Kerjakan sebanyak mungkin sebelum waktu habis."
def lajur(i, nama, arah, pindah, selang, detik, panjang, bs, bd, baik, cukup, penjelasan, instruksi):
    return {"id": i, "nama": nama, "bentuk": "lajur", "baik": baik, "cukup": cukup, "penjelasan": penjelasan, "instruksi": instruksi,
            "lajur": {"selang": selang, "detik": detik, "panjang": panjang, "pindah": pindah, "arah": arah, "belajarSelang": bs, "belajarDetik": bd}}
CARA_JUMLAH = "Tulis digit terakhirnya saja (8 + 7 = 15, tulis 5).\nAda 9: angka lain turun 1. Ada 8: turun 2. Ada 7: turun 3."
def butir(*x): return [{"teks": t, "bobot": w, "saran": s} for t, w, s in x]
def gambar(i, nama, penjelasan, instruksi, daftar):
    return {"id": i, "nama": nama, "bentuk": "gambar", "detik": 600, "baik": 75, "cukup": 50, "penjelasan": penjelasan, "instruksi": instruksi, "butir": daftar}

UMUM = [("Garis tegas, tidak banyak dihapus atau diulang", 2, "Tarik garis sekali dengan mantap. Kurangi menghapus."),
        ("Gambar selesai sebelum waktu habis", 2, "Buat bentuk utama dulu, detail belakangan."),
        ("Kertas tidak diputar-putar saat menggambar", 1, "Biarkan kertas tetap tegak.")]
jenis = [
    pilihan("aritmatika", "Aritmatika", "aritmatika", 20, 600, "Hitung tambah, kurang, kali, bagi. Pecah angka besar jadi puluhan dan satuan.", PILIH),
    pilihan("desimal", "Desimal dan Pecahan", "desimal", 15, 600, "Samakan banyak angka di belakang koma sebelum menambah atau mengurang.", PILIH),
    pilihan("persen", "Persen", "persen", 15, 600, "Cari 10% dulu (buang satu nol). Persen lain dibuat dari 10%.", PILIH),
    pilihan("deret", "Deret Angka", "deret", 15, 600, "Tulis jarak antar angka. Kalau tidak berpola, cek perkalian atau selang-seling.", PILIH),
    pilihan("cerita", "Matematika Cerita", "bank", 10, 600, "Baca pertanyaannya dulu, baru cari angka yang dibutuhkan.", PILIH),
    pilihan("verbal", "Verbal", "bank", 30, 600, "Persamaan kata, lawan kata, dan hubungan kata. Untuk hubungan kata, ucapkan dulu kalimatnya.", PILIH),
    pilihan("ketelitian", "Ketelitian", "bank", 30, 360, "Bandingkan sepotong demi sepotong, jangan sekaligus.", PILIH),
    pilihan("logika", "Logika Gambar", "bank", 20, 600, "Cek satu ciri dalam satu waktu: arah, jumlah, bentuk, lalu warna.", PILIH),
    pilihan("spasial", "Spasial", "bank", 12, 480, "Cari bangun yang sama setelah diputar. Bayangan cermin bukan jawaban.", PILIH),
    lajur("kraepelin", "Kraepelin", "bawah", True, 50, 15, 28, 3, 15, 12, 8, CARA_JUMLAH,
          "Jumlahkan dua angka yang berdekatan dari bawah ke atas. Isikan digit terakhirnya saja. Lajur berpindah otomatis."),
    lajur("koran", "Tes Koran", "atas", False, 20, 180, 60, 2, 30, 150, 100, CARA_JUMLAH,
          "Jumlahkan dua angka yang berdekatan dari atas ke bawah. Isikan digit terakhirnya saja. Garis penanda muncul berkala. Lanjutkan terus."),
    gambar("warteg", "Warteg", "Delapan kotak berisi tanda awal. Lanjutkan tiap tanda menjadi gambar.",
           "Buat 8 kotak di kertas. Isi tanda awal seperti lembar tes, lalu lanjutkan menjadi gambar. Tulis urutan pengerjaan dan judul tiap gambar.",
           butir(("Kedelapan kotak terisi", 3, "Isi semua kotak, walau sederhana."),
                 ("Tanda awal menjadi bagian dari gambar", 3, "Sambungkan gambar ke titik atau garis yang sudah ada."),
                 ("Gambar antar kotak tidak diulang", 2, "Buat tema berbeda di tiap kotak."),
                 ("Ada gambar benda mati dan makhluk hidup", 1, "Campurkan benda, tumbuhan, hewan, atau orang."),
                 ("Tiap gambar diberi judul dan urutan", 1, "Tulis nomor urut dan judul singkat."), *UMUM)),
    gambar("pohon", "Gambar Pohon", "Gambar satu pohon berkayu yang utuh.",
           "Di kertas kosong, gambar satu pohon berkayu. Bukan bambu, pisang, kelapa, cemara, atau rumput.",
           butir(("Pohon berkayu (bukan bambu, pisang, kelapa, atau cemara)", 3, "Pilih pohon seperti mangga atau jambu."),
                 ("Ada akar, batang, dahan, ranting, dan daun", 3, "Gambar kelima bagian itu."),
                 ("Tinggi gambar memenuhi setidaknya setengah kertas", 2, "Perbesar gambar."),
                 ("Posisinya kira-kira di tengah kertas", 2, "Mulai dari tengah, sisakan ruang di sekeliling."),
                 ("Nama pohon dituliskan", 1, "Tulis nama pohonnya."), *UMUM)),
    gambar("orang", "Gambar Orang", "Gambar satu orang utuh yang sedang melakukan sesuatu.",
           "Di kertas kosong, gambar satu orang utuh dari kepala sampai kaki yang sedang beraktivitas. Tulis usia, jenis kelamin, dan kegiatannya.",
           butir(("Badan utuh dari kepala sampai kaki", 3, "Jangan potong di dada atau lutut."),
                 ("Wajah lengkap: mata, hidung, mulut, telinga", 2, "Lengkapi bagian wajah."),
                 ("Tangan terlihat beserta jarinya", 2, "Jangan sembunyikan tangan di saku atau belakang."),
                 ("Sedang melakukan kegiatan yang jelas", 3, "Gambarkan alat atau gerak kerjanya."),
                 ("Usia, jenis kelamin, dan kegiatan dituliskan", 1, "Tambahkan keterangan singkat."), *UMUM)),
]

posisi = [
    ("op", "Manufaktur", "Operator Produksi", "kraepelin logika ketelitian aritmatika pohon"),
    ("qc", "Manufaktur", "Quality Control", "ketelitian logika spasial persen koran orang"),
    ("admprod", "Manufaktur", "Admin Produksi", "koran ketelitian desimal verbal pohon"),
    ("kasir", "Retail", "Kasir", "koran aritmatika persen ketelitian verbal warteg"),
    ("pramu", "Retail", "Pramuniaga", "verbal aritmatika persen warteg orang"),
    ("admtoko", "Retail", "Admin Toko", "ketelitian verbal cerita persen pohon"),
    ("picker", "Warehouse", "Picker/Packer", "kraepelin ketelitian spasial aritmatika orang"),
    ("checker", "Warehouse", "Checker", "kraepelin ketelitian cerita deret pohon"),
    ("admgud", "Warehouse", "Admin Gudang", "koran ketelitian cerita desimal warteg"),
]

VERSI = 1
bank = {"skema": 1, "versi": VERSI, "jenis": jenis,
        "posisi": [{"id": i, "industri": d, "nama": n, "paket": p.split()} for i, d, n, p in posisi], "soal": soal}
(SUMBER.parent / "bank.json").write_text(json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + "\n")
print({t: sum(s["tes"] == t for s in soal) for t in ["verbal", "cerita", "ketelitian", "logika", "spasial"]}, len(soal))
