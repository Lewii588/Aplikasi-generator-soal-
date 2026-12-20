# -*- coding: utf-8 -*-
import csv
import html
import math
import random
import textwrap
import tkinter as tk
from collections import Counter
from fractions import Fraction
from math import comb, perm, factorial as fak
from tkinter import ttk, messagebox, filedialog, scrolledtext

UI = {
    "bg": "#F6F5F2",
    "surface": "#FFFFFF",
    "ink": "#18181B",
    "muted": "#52525B",
    "line": "#E4E4E7",
    "brand": "#4338CA",
    "brand_hover": "#3730A3",
    "ok": "#047857",
    "soft": "#EEF2FF",
}


def fmt_val(v):
    if isinstance(v, Fraction):
        return f"{v.numerator}/{v.denominator}"
    return f"{v:,}".replace(",", ".")


def kode_paket(i):
    label = ""
    n = i
    while True:
        label = chr(65 + (n % 26)) + label
        n = n // 26 - 1
        if n < 0:
            break
    return label


def d_logika_baris(r):
    n = r.randint(3, 6)
    ans = pow(2, n)
    return (
        f"Diberikan rumus proposisi majemuk dengan {n} variabel atomik (p_1, ..., p_{n}). Berapa banyak baris valuasi pada tabel kebenaran lengkapnya?",
        ans,
        f"2^n = {ans}",
        [2 * n, n * n],
    )


def d_logika_ekuivalensi(r):
    k = r.randint(2, 4)
    dalam = pow(2, k)
    ans = pow(2, dalam)
    return (
        f"Suatu ekspresi logika predikat memiliki {k} kuantifikasi bebas yang saling independen dengan domain berukuran 2. Berapa banyak interpretasi kebenaran yang mungkin?",
        ans,
        f"2^(2^k) = 2^{dalam}",
        [dalam, 2 * dalam],
    )


def d_pigeonhole(r):
    k = r.randint(3, 7)
    n = r.randint(15, 50)
    ans = (n - 1) // k + 1
    return (
        f"Menurut Prinsip Rumah Merpati (Pigeonhole Principle), jika {n} objek ditempatkan ke dalam {k} kotak, berapa jaminan minimum objek di dalam satu kotak yang sama?",
        ans,
        f"floor(({n}-1)/{k}) + 1",
        [n // k, (n + k) // k],
    )


def d_inklusi_eksklusi(r):
    u = r.randint(80, 150)
    a = r.randint(35, 70)
    b = r.randint(30, 65)
    irisan = r.randint(10, 25)
    gabungan = a + b - irisan
    ans = u - gabungan
    return (
        f"Dalam himpunan semesta |U| = {u}, diketahui |A| = {a}, |B| = {b}, dan |A irisan B| = {irisan}. Berapa banyak elemen yang bukan anggota A maupun B, yaitu |(A gabungan B)^c|?",
        ans,
        "|U| - (|A| + |B| - |A irisan B|)",
        [u - (a + b), gabungan],
    )


def d_relasi_ekuivalensi(r):
    m, n = r.randint(2, 4), r.randint(2, 4)
    ans = pow(2, m * n)
    return (
        f"Misalkan |A| = {m} dan |B| = {n}. Berapa kardinalitas himpunan kuasa P(A x B) yang menyatakan seluruh relasi biner dari A ke B?",
        ans,
        f"2^(|A|*|B|) = 2^{m * n}",
        [pow(2, m + n), m * n],
    )


def d_relasi_antisimetris(r):
    n = r.randint(2, 5)
    pasang = n * (n - 1) // 2
    ans = pow(2, n) * pow(3, pasang)
    return (
        f"Pada himpunan A dengan |A| = {n}, berapa banyak relasi biner R pada A yang bersifat antisimetris?",
        ans,
        f"2^n * 3^(n(n-1)/2)",
        [pow(2, n * n), pow(3, pasang)],
    )


def d_fungsi_bijektif(r):
    n = r.randint(4, 8)
    return (
        f"Jika |A| = |B| = {n}, berapa banyak fungsi bijektif (korespondensi satu-ke-satu) f: A -> B yang dapat dibentuk?",
        fak(n),
        f"{n}!",
        [pow(n, n), perm(n, n - 1)],
    )


def d_kongruensi_linear(r):
    m = r.choice([7, 11, 13, 17])
    a = r.randint(2, m - 2)
    b = r.randint(1, m - 1)
    x = r.randint(10, 99)
    ans = (a * x + b) % m
    return (
        f"Tentukan residu terkecil x mod {m} yang kongruen dengan {a} * {x} + {b} (mod {m}) dalam aritmetika modular Z_{m}.",
        ans,
        f"({a}*{x} + {b}) mod {m}",
        [(a * x) % m, (a * x + b) // m],
    )


def d_komb_distribusi(r):
    n = r.randint(5, 10)
    k = r.randint(3, 6)
    ans = comb(n + k - 1, k - 1)
    return (
        f"Berapa banyak solusi bilangan bulat non-negatif untuk persamaan x_1 + x_2 + ... + x_{k} = {n} (kombinasi dengan pengulangan)?",
        ans,
        f"C({n}+{k}-1, {k}-1)",
        [comb(n, k), perm(n + k - 1, k - 1)],
    )


def d_peluang_kondisional(r):
    m, b = r.randint(3, 6), r.randint(2, 5)
    ans = Fraction(comb(m, 2), comb(m + b, 2))
    p_merah = Fraction(m, m + b)
    return (
        f"Sebuah urn berisi {m} bola merah dan {b} bola biru. Jika 2 bola diambil serentak secara acak, berapakah peluang keduanya berwarna merah?",
        ans,
        f"C({m},2) / C({m + b},2)",
        [p_merah * p_merah, Fraction(comb(b, 2), comb(m + b, 2))],
    )


def d_graf_bipartite(r):
    m, n = r.randint(3, 6), r.randint(3, 6)
    return (
        f"Berapa banyak sisi pada graf bipartit lengkap K_{{{m},{n}}}?",
        m * n,
        f"m * n = {m} * {n}",
        [m + n, comb(m + n, 2)],
    )


def d_pohon_spanning(r):
    n = r.randint(4, 9)
    ans = pow(n, n - 2)
    return (
        f"Menurut Rumus Cayley, berapa banyak pohon merentang (spanning tree) berlabel yang dapat dibentuk dari graf lengkap K_{n}?",
        ans,
        f"n^(n-2) = {n}^{n - 2}",
        [fak(n - 1), comb(n, 2)],
    )


def d_rekurensi_fibonacci(r):
    n = r.randint(5, 11)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return (
        f"Diberikan barisan rekurensi F_0 = 0, F_1 = 1, dan F_k = F_{{k-1}} + F_{{k-2}} untuk k >= 2. Berapakah nilai F_{n}?",
        a,
        f"Rekurensi Fibonacci ke-{n}",
        [b, a + 1],
    )


BANK_TEMPLATE = {
    "Logika & Kuantor": [d_logika_baris, d_logika_ekuivalensi],
    "Himpunan & Pigeonhole": [d_pigeonhole, d_inklusi_eksklusi],
    "Relasi & Fungsi": [d_relasi_ekuivalensi, d_relasi_antisimetris, d_fungsi_bijektif],
    "Teori Bilangan (Mod)": [d_kongruensi_linear],
    "Kombinatorika": [d_komb_distribusi],
    "Peluang Diskrit": [d_peluang_kondisional],
    "Graf & Pohon": [d_graf_bipartite, d_pohon_spanning],
    "Rekurensi": [d_rekurensi_fibonacci],
}


def buat_pengecoh(ans, salah, rng):
    if isinstance(ans, Fraction):
        n, d = ans.numerator, ans.denominator
        cad = [Fraction(n + 1, d), Fraction(n, d + 1), 1 - ans] + [Fraction(1, i) for i in range(2, 18)]
        valid = lambda x: 0 < x < 1
    else:
        cad = [ans + 1, ans - 1, ans * 2, ans // 2] + [ans + i for i in range(2, 14)]
        valid = lambda x: x >= 0
    salah = list(salah)
    rng.shuffle(salah)
    out = []
    for x in salah + cad:
        if valid(x) and x != ans and x not in out:
            out.append(x)
        if len(out) == 3:
            break
    return out


def bangun_bank(topik, n, rng):
    bank, seen = [], set()
    for _ in range(n * 80):
        teks, ans, rumus, salah = rng.choice(BANK_TEMPLATE[topik])(rng)
        if teks not in seen:
            seen.add(teks)
            bank.append((topik, teks, ans, rumus, buat_pengecoh(ans, salah, rng)))
            if len(bank) >= n:
                break
    return bank


def jalankan_proses(judul, n_paket, n_bank, seed, komposisi):
    if n_paket <= 0 or n_bank <= 0:
        raise ValueError("Jumlah paket dan ukuran bank soal (N) harus minimal 1.")
    if any(k < 0 for k in komposisi.values()):
        raise ValueError("Jumlah soal per topik tidak boleh negatif.")
    aktif = {t: k for t, k in komposisi.items() if k > 0}
    if not aktif:
        raise ValueError("Pilih minimal satu topik dengan jumlah soal > 0.")
    if any(k > n_bank for k in aktif.values()):
        raise ValueError("Jumlah soal per topik tidak boleh lebih besar dari ukuran bank (N).")

    seed_final = seed if seed is not None else random.randrange(1000, 999999)
    rng = random.Random(seed_final)

    bank = {t: bangun_bank(t, n_bank, rng) for t in aktif}
    for t, k in aktif.items():
        if len(bank[t]) < k:
            raise ValueError(f"Topik '{t}' hanya menghasilkan {len(bank[t])} soal unik.")

    K = sum(aktif.values())
    C = {t: comb(len(bank[t]), k) for t, k in aktif.items()}
    total_kombinasi = math.prod(C.values()) * fak(K)
    if n_paket > total_kombinasi:
        raise ValueError("Jumlah paket melebihi total kemungkinan paket unik.")

    paket_list, dipakai = [], set()
    percobaan = 0
    while len(paket_list) < n_paket and percobaan < max(500, n_paket * 50):
        percobaan += 1
        terpilih = [item for t, k in aktif.items() for item in rng.sample(bank[t], k)]
        rng.shuffle(terpilih)
        sig = tuple(x[1] for x in terpilih)
        if sig in dipakai:
            continue
        dipakai.add(sig)
        butir = []
        for item in terpilih:
            kunci_str = fmt_val(item[2])
            opsi = [kunci_str] + [fmt_val(w) for w in item[4]]
            rng.shuffle(opsi)
            huruf = "ABCD"[opsi.index(kunci_str)]
            butir.append((item, opsi, huruf))
        paket_list.append(butir)

    if len(paket_list) < n_paket:
        raise ValueError("Tidak cukup variasi paket unik. Naikkan ukuran bank soal (N).")

    teks_paket, csv_rows = [], []
    for idx, butir in enumerate(paket_list):
        kode = kode_paket(idx)
        baris = [
            f"{judul.upper()}  |  PAKET {kode}  |  Seed {seed_final}",
            f"Nama: ________________________   NIM: _______________   Jumlah: {K} soal",
            "=" * 74,
            "",
        ]
        for no, (item, opsi, huruf) in enumerate(butir, 1):
            baris.append(textwrap.fill(f"{no}. [{item[0]}] {item[1]}", 82, subsequent_indent="    "))
            baris += [f"    {h}. {o}" for h, o in zip("ABCD", opsi)] + [""]
            csv_rows.append({
                "paket": kode, "nomor": no, "topik": item[0], "soal": item[1],
                "A": opsi[0], "B": opsi[1], "C": opsi[2], "D": opsi[3],
                "kunci": huruf, "nilai": fmt_val(item[2]), "rumus": item[3],
            })
        teks_paket.append((kode, "\n".join(baris)))

    kunci_lines = []
    for idx, butir in enumerate(paket_list):
        kode = kode_paket(idx)
        kunci_lines.append(f"KUNCI PAKET {kode}")
        kunci_lines += [f"  {no:02d}. {huruf}  ({fmt_val(item[2])})  -  {item[3]}" for no, (item, _, huruf) in enumerate(butir, 1)]
        kunci_lines.append("")

    ekspektasi = sum((k * k) / len(bank[t]) for t, k in aktif.items())
    stats = [(t, k, len(bank[t]), C[t], k / len(bank[t])) for t, k in aktif.items()]
    peluang_sama = (1 / total_kombinasi) if total_kombinasi < 1e300 else 0.0
    return {
        "judul": judul, "seed": seed_final, "n_paket": n_paket, "K": K,
        "total": total_kombinasi, "peluang_sama": peluang_sama,
        "ekspektasi": ekspektasi, "stats": stats,
        "paket_list": paket_list, "teks_paket": teks_paket,
        "kunci_teks": "\n".join(kunci_lines), "csv_rows": csv_rows,
    }


def ekspor_kunci_terpisah(meta, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"KUNCI JAWABAN - {meta['judul'].upper()} (Seed {meta['seed']})\n")
        f.write("=" * 64 + "\n\n")
        f.write(meta["kunci_teks"])


def hitung_skor_paket(meta, kode_paket_target, jawaban_mahasiswa):
    peta_paket = {}
    for idx, butir in enumerate(meta["paket_list"]):
        kode = kode_paket(idx)
        peta_paket[kode] = [huruf for _, _, huruf in butir]

    kunci = peta_paket.get(kode_paket_target.strip().upper())
    if not kunci:
        raise ValueError("Kode paket tidak ditemukan.")

    bersih = [x.strip().upper() for x in jawaban_mahasiswa if x.strip()]
    benar = 0
    for i, huruf_kunci in enumerate(kunci):
        if i < len(bersih) and bersih[i] == huruf_kunci:
            benar += 1

    total_soal = len(kunci)
    nilai = (benar / total_soal) * 100 if total_soal else 0
    return benar, total_soal, round(nilai, 2)


def render_html(meta):
    sections = []
    for idx, butir in enumerate(meta["paket_list"]):
        kode = kode_paket(idx)
        cards = []
        for no, (item, opsi, huruf) in enumerate(butir, 1):
            li = "".join(f"<li>{h}. {html.escape(o)}</li>" for h, o in zip("ABCD", opsi))
            cards.append(
                f"<div class='q'><p>{no}. [{html.escape(item[0])}] {html.escape(item[1])}</p>"
                f"<ul>{li}</ul><small class='ans'>Kunci: {huruf} ({html.escape(fmt_val(item[2]))}) - {html.escape(item[3])}</small></div>"
            )
        sections.append(
            f"<article class='page'><h2>{html.escape(meta['judul'])} - Paket {kode}</h2>"
            f"<p class='sub'>Seed {meta['seed']} - {meta['K']} soal - Nama: ___________________</p>{''.join(cards)}</article>"
        )
    return (
        f"<!doctype html><html lang='id'><head><meta charset='utf-8'><title>{html.escape(meta['judul'])}</title>"
        "<style>body{font-family:Arial,sans-serif;background:#f4f4f5;margin:0;padding:24px}"
        ".page{background:#fff;max-width:780px;margin:0 auto 24px;padding:32px 40px;border-radius:8px;page-break-after:always}"
        ".sub{color:#52525b;border-bottom:2px solid #18181b;padding-bottom:10px}.q{margin:14px 0}"
        "ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:4px 16px;padding-left:18px;margin:6px 0}"
        ".ans{color:#047857;display:none}@media print{body{background:#fff;padding:0}.ans{display:block}}</style></head>"
        f"<body>{''.join(sections)}</body></html>"
    )


class SoalPaketApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("SoalPaket - Generator Paket Soal Matematika Diskrit")
        self.geometry("1240x800")
        self.minsize(980, 620)
        self.configure(bg=UI["bg"])
        self.meta = None

        self._init_style()
        self._build_topbar()
        self._build_main()
        self.generate()

    def _init_style(self):
        st = ttk.Style(self)
        st.theme_use("clam")
        st.configure("App.TFrame", background=UI["bg"])
        st.configure("Card.TFrame", background=UI["surface"], relief="solid", borderwidth=1)
        st.configure("Card.TLabel", background=UI["surface"], foreground=UI["ink"], font=("Segoe UI", 9))
        st.configure("Muted.TLabel", background=UI["surface"], foreground=UI["muted"], font=("Segoe UI", 8))
        st.configure("Brand.TButton", background=UI["brand"], foreground="#fff", font=("Segoe UI", 9, "bold"), padding=(12, 8))
        st.map("Brand.TButton", background=[("active", UI["brand_hover"])])
        st.configure("Sub.TButton", background=UI["soft"], foreground=UI["brand"], font=("Segoe UI", 9, "bold"), padding=(10, 6))
        st.configure("TNotebook.Tab", padding=(14, 8), font=("Segoe UI", 9, "bold"))

    def _build_topbar(self):
        bar = tk.Frame(self, bg=UI["surface"], height=64, highlightbackground=UI["line"], highlightthickness=1)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        tk.Label(bar, text="SoalPaket", bg=UI["surface"], fg=UI["brand"], font=("Segoe UI", 16, "bold")).pack(side="left", padx=(20, 8))
        tk.Label(bar, text="INPUT -> PROSES -> OUTPUT", bg=UI["surface"], fg=UI["muted"], font=("Segoe UI", 9, "bold")).pack(side="left")

        btns = tk.Frame(bar, bg=UI["surface"])
        btns.pack(side="right", padx=16)
        ttk.Button(btns, text="Ekspor Kunci", style="Sub.TButton", command=self.save_kunci).pack(side="left", padx=3)
        ttk.Button(btns, text="Ekspor .TXT", style="Sub.TButton", command=self.save_txt).pack(side="left", padx=3)
        ttk.Button(btns, text="Ekspor .CSV", style="Sub.TButton", command=self.save_csv).pack(side="left", padx=3)
        ttk.Button(btns, text="Ekspor .HTML", style="Sub.TButton", command=self.save_html).pack(side="left", padx=3)

    def _build_main(self):
        wrap = ttk.Frame(self, style="App.TFrame", padding=12)
        wrap.pack(fill="both", expand=True)

        left = ttk.Frame(wrap, style="Card.TFrame", padding=14, width=300)
        left.pack(side="left", fill="y", padx=(0, 12))
        left.pack_propagate(False)

        ttk.Label(left, text="1. INPUT", style="Muted.TLabel", font=("Segoe UI", 8, "bold")).pack(anchor="w")
        ttk.Label(left, text="Pengaturan Paket", style="Card.TLabel", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 8))

        self.v_judul = tk.StringVar(value="Ujian Matematika Diskrit")
        self.v_paket = tk.StringVar(value="3")
        self.v_bank = tk.StringVar(value="10")
        self.v_seed = tk.StringVar(value="2026")
        self.k_vars = {t: tk.StringVar(value="2") for t in BANK_TEMPLATE}

        self._field_entry(left, "Judul Ujian", self.v_judul)
        self._field_spin(left, "Jumlah Paket", self.v_paket, 1, 30)
        self._field_spin(left, "Bank / Topik (N)", self.v_bank, 2, 30)
        self._field_entry(left, "Seed (opsional)", self.v_seed)

        ttk.Separator(left, orient="horizontal").pack(fill="x", pady=10)
        ttk.Label(left, text="Komposisi Topik", style="Card.TLabel", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 4))
        for t, var in self.k_vars.items():
            var.trace_add("write", lambda *_: self._sync_total())
            self._field_spin(left, t, var, 0, 10)

        self.lbl_sum = ttk.Label(left, text="Total soal / paket: 16", style="Muted.TLabel")
        self.lbl_sum.pack(anchor="w", pady=(8, 10))
        ttk.Button(left, text="Generate Paket Soal", style="Brand.TButton", command=self.generate).pack(fill="x")

        right = ttk.Frame(wrap, style="App.TFrame")
        right.pack(side="right", fill="both", expand=True)

        kpi_row = ttk.Frame(right, style="App.TFrame")
        kpi_row.pack(fill="x", pady=(0, 10))
        self.kpi_lbl = {}
        for i, (key, title) in enumerate([("paket", "PAKET"), ("soal", "SOAL/PAKET"), ("total", "KOMBINASI"), ("eksp", "EKSPEKTASI IRISAN")]):
            c = ttk.Frame(kpi_row, style="Card.TFrame", padding=(12, 8))
            c.pack(side="left", fill="x", expand=True, padx=(0 if i == 0 else 6, 0))
            ttk.Label(c, text=title, style="Muted.TLabel").pack(anchor="w")
            lbl = ttk.Label(c, text="-", style="Card.TLabel", font=("Segoe UI", 13, "bold"))
            lbl.pack(anchor="w")
            self.kpi_lbl[key] = lbl

        self.nb = ttk.Notebook(right)
        self.nb.pack(fill="both", expand=True)

    def _field_entry(self, p, label, var):
        row = ttk.Frame(p, style="Card.TFrame")
        row.pack(fill="x", pady=3)
        ttk.Label(row, text=label, style="Card.TLabel").pack(side="left")
        ttk.Entry(row, textvariable=var, width=17).pack(side="right")

    def _field_spin(self, p, label, var, lo, hi):
        row = ttk.Frame(p, style="Card.TFrame")
        row.pack(fill="x", pady=3)
        ttk.Label(row, text=label, style="Card.TLabel").pack(side="left")
        ttk.Spinbox(row, from_=lo, to=hi, textvariable=var, width=6).pack(side="right")

    def _sync_total(self):
        tot = sum(max(0, int(v.get())) for v in self.k_vars.values() if v.get().strip().lstrip("-").isdigit())
        self.lbl_sum.config(text=f"Total soal / paket: {tot}")

    def generate(self):
        try:
            s_raw = self.v_seed.get().strip()
            seed = int(s_raw) if s_raw else None
            komp = {t: int(v.get()) for t, v in self.k_vars.items()}
            meta = jalankan_proses(
                self.v_judul.get().strip() or "Ujian Matematika Diskrit",
                int(self.v_paket.get()),
                int(self.v_bank.get()),
                seed,
                komp,
            )
        except (ValueError, tk.TclError) as e:
            msg = str(e) if "invalid literal" not in str(e) else "Pastikan semua input angka berupa bilangan bulat."
            messagebox.showerror("Input Tidak Valid", msg)
            return

        self.meta = meta
        self.v_seed.set(str(meta["seed"]))
        self.kpi_lbl["paket"].config(text=str(meta["n_paket"]))
        self.kpi_lbl["soal"].config(text=str(meta["K"]))
        self.kpi_lbl["total"].config(text=f"{meta['total']:.2e}")
        self.kpi_lbl["eksp"].config(text=f"{meta['ekspektasi']:.2f}")

        for tab in self.nb.tabs():
            self.nb.forget(tab)

        for kode, isi in meta["teks_paket"]:
            f = ttk.Frame(self.nb)
            txt = scrolledtext.ScrolledText(f, wrap="word", font=("Consolas", 10), bg=UI["surface"], fg=UI["ink"], relief="flat", padx=16, pady=14)
            txt.insert("1.0", isi)
            txt.configure(state="disabled")
            txt.pack(fill="both", expand=True)
            self.nb.add(f, text=f"Paket {kode}")

        fk = ttk.Frame(self.nb)
        tk_txt = scrolledtext.ScrolledText(fk, wrap="word", font=("Consolas", 10), bg=UI["surface"], fg=UI["ok"], relief="flat", padx=16, pady=14)
        tk_txt.insert("1.0", meta["kunci_teks"])
        tk_txt.configure(state="disabled")
        tk_txt.pack(fill="both", expand=True)
        self.nb.add(fk, text="Kunci Jawaban")

        fa = ttk.Frame(self.nb, padding=12)
        card = ttk.Frame(fa, style="Card.TFrame", padding=16)
        card.pack(fill="both", expand=True)
        ttk.Label(card, text="PROSES MATEMATIKA - Cakupan Topik (k/N)", style="Card.TLabel", font=("Segoe UI", 10, "bold")).pack(anchor="w")

        cv = tk.Canvas(card, height=max(140, len(meta["stats"]) * 38 + 16), bg=UI["surface"], highlightthickness=0)
        cv.pack(fill="x", pady=10)
        y = 10
        for topik, k, n, c_val, rasio in meta["stats"]:
            cv.create_text(4, y + 10, text=f"{topik} ({k}/{n})", anchor="w", font=("Segoe UI", 9, "bold"), fill=UI["ink"])
            cv.create_rectangle(185, y, 555, y + 20, fill=UI["line"], outline="")
            cv.create_rectangle(185, y, 185 + max(4, int(370 * rasio)), y + 20, fill=UI["brand"], outline="")
            cv.create_text(567, y + 10, text=f"{rasio:.0%} - C={fmt_val(c_val)}", anchor="w", font=("Segoe UI", 9), fill=UI["muted"])
            y += 36

        k_fakt = fmt_val(fak(meta["K"])) if meta["K"] <= 20 else f"{fak(meta['K']):.3e}"
        ringkasan = "\n".join([
            f"Seed Reproduksi         : {meta['seed']}",
            f"Permutasi Urutan (K!)   : {meta['K']}! = {k_fakt}",
            f"Aturan Perkalian (Total): {meta['total']:.3e} paket unik",
            f"Peluang 2 Paket Sama    : {meta['peluang_sama']:.3e}",
            f"Ekspektasi Soal Sama    : {meta['ekspektasi']:.2f} butir per pasangan paket",
        ])
        box = tk.Text(card, height=6, relief="flat", bg=UI["soft"], fg=UI["ink"], font=("Consolas", 10), padx=12, pady=10)
        box.insert("1.0", ringkasan)
        box.configure(state="disabled")
        box.pack(fill="x", pady=(6, 0))
        self.nb.add(fa, text="Analisis")

        fc = ttk.Frame(self.nb, padding=12)
        self._build_koreksi_tab(fc, meta)
        self.nb.add(fc, text="Koreksi")

    def _build_koreksi_tab(self, parent, meta):
        card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        card.pack(fill="both", expand=True)

        ttk.Label(card, text="KOREKSI JAWABAN MAHASISWA", style="Card.TLabel", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 8))

        kode_tersedia = [kode_paket(i) for i in range(meta["n_paket"])]
        row1 = ttk.Frame(card, style="Card.TFrame")
        row1.pack(fill="x", pady=4)
        ttk.Label(row1, text="Kode Paket:", style="Card.TLabel").pack(side="left")
        cb_paket = ttk.Combobox(row1, values=kode_tersedia, state="readonly", width=8)
        cb_paket.set(kode_tersedia[0])
        cb_paket.pack(side="left", padx=8)

        ttk.Label(card, text="Jawaban Mahasiswa (pisahkan dengan koma, misal: A, B, C, D):", style="Muted.TLabel").pack(anchor="w", pady=(8, 4))
        txt_jawab = tk.Text(card, height=5, font=("Consolas", 10), relief="solid", borderwidth=1)
        txt_jawab.pack(fill="x")

        lbl_hasil = ttk.Label(card, text="Skor: -", style="Card.TLabel", font=("Segoe UI", 11, "bold"))
        lbl_hasil.pack(anchor="w", pady=(10, 6))

        def hitung():
            try:
                raw_list = txt_jawab.get("1.0", "end").replace("\n", ",").split(",")
                benar, total, nilai = hitung_skor_paket(self.meta, cb_paket.get(), raw_list)
                lbl_hasil.config(text=f"Skor Paket {cb_paket.get()}: {benar}/{total} benar  |  Nilai: {nilai}")
            except ValueError as e:
                messagebox.showerror("Koreksi Gagal", str(e))

        ttk.Button(card, text="Hitung Skor", style="Brand.TButton", command=hitung).pack(anchor="w")

    def save_kunci(self):
        if not self.meta:
            return
        p = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile=f"kunci_seed_{self.meta['seed']}.txt",
            filetypes=[("Text", "*.txt")],
        )
        if p:
            ekspor_kunci_terpisah(self.meta, p)
            messagebox.showinfo("Berhasil", f"Kunci jawaban tersimpan ke {p}")

    def save_txt(self):
        if not self.meta:
            return
        p = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt")])
        if p:
            body = "\n\n".join(f"=== PAKET {k} ===\n{t}" for k, t in self.meta["teks_paket"]) + "\n\n" + self.meta["kunci_teks"]
            open(p, "w", encoding="utf-8").write(body)
            messagebox.showinfo("Berhasil", f"Tersimpan ke {p}")

    def save_csv(self):
        if not self.meta or not self.meta["csv_rows"]:
            return
        p = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if p:
            with open(p, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(self.meta["csv_rows"][0].keys()))
                w.writeheader()
                w.writerows(self.meta["csv_rows"])
            messagebox.showinfo("Berhasil", f"Tersimpan ke {p}")

    def save_html(self):
        if not self.meta:
            return
        p = filedialog.asksaveasfilename(defaultextension=".html", filetypes=[("HTML", "*.html")])
        if p:
            open(p, "w", encoding="utf-8").write(render_html(self.meta))
            messagebox.showinfo("Berhasil", f"Tersimpan ke {p}")


if __name__ == "__main__":
    SoalPaketApp().mainloop()
