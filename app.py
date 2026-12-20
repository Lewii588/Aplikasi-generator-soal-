# -*- coding: utf-8 -*-
import csv
import html
import math
import random
import textwrap
import streamlit as st
from fractions import Fraction
from math import comb, perm, factorial as fak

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


# =========================
# ANTARMUKA STREAMLIT
# =========================

st.set_page_config(
    page_title="SoalPaket - Generator Soal Matematika Diskrit",
    page_icon="📝",
    layout="wide",
)

st.title("📝 SoalPaket")
st.caption("Generator Paket Soal Matematika Diskrit | INPUT → PROSES → OUTPUT")

if "meta" not in st.session_state:
    st.session_state.meta = None

with st.sidebar:
    st.header("1. INPUT")
    st.subheader("Pengaturan Paket")

    judul = st.text_input("Judul Ujian", value="Ujian Matematika Diskrit")
    n_paket = st.number_input("Jumlah Paket", min_value=1, max_value=30, value=3, step=1)
    n_bank = st.number_input("Bank Soal per Topik (N)", min_value=2, max_value=30, value=10, step=1)
    seed_raw = st.text_input("Seed (opsional)", value="2026",
                             help="Seed yang sama akan menghasilkan variasi paket yang sama.")

    st.markdown("**Komposisi Topik**")
    komposisi = {}
    for topik in BANK_TEMPLATE:
        komposisi[topik] = st.number_input(
            topik, min_value=0, max_value=10, value=2, step=1, key=f"komp_{topik}"
        )

    total_soal = sum(komposisi.values())
    st.info(f"Total soal per paket: **{total_soal}**")

    generate_clicked = st.button("🚀 Generate Paket Soal", type="primary", use_container_width=True)

if generate_clicked:
    try:
        seed = int(seed_raw.strip()) if seed_raw.strip() else None
        st.session_state.meta = jalankan_proses(
            judul.strip() or "Ujian Matematika Diskrit",
            int(n_paket),
            int(n_bank),
            seed,
            {k: int(v) for k, v in komposisi.items()},
        )
        st.success("Paket soal berhasil dibuat.")
    except ValueError as e:
        st.session_state.meta = None
        st.error(str(e))
    except Exception as e:
        st.session_state.meta = None
        st.exception(e)

meta = st.session_state.meta

if meta is None:
    st.info("Atur parameter di panel kiri, lalu klik **Generate Paket Soal**.")
    st.markdown(
        """
        **Fitur aplikasi**
        - Membuat paket soal unik dari 8 topik Matematika Diskrit.
        - Mengacak urutan soal dan pilihan jawaban A–D.
        - Menghitung kemungkinan kombinasi paket.
        - Menyediakan kunci jawaban, analisis, dan koreksi nilai.
        - Mengunduh hasil dalam format TXT, CSV, dan HTML.
        """
    )
else:
    st.divider()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("PAKET", meta["n_paket"])
    c2.metric("SOAL / PAKET", meta["K"])
    c3.metric("KOMBINASI", f'{meta["total"]:.2e}')
    c4.metric("EKSPEKTASI IRISAN", f'{meta["ekspektasi"]:.2f}')

    tab_names = [f"Paket {kode}" for kode, _ in meta["teks_paket"]]
    tab_names += ["Kunci Jawaban", "Analisis", "Koreksi"]
    tabs = st.tabs(tab_names)

    for tab, (kode, isi) in zip(tabs, meta["teks_paket"]):
        with tab:
            st.text(isi)

    key_tab = tabs[len(meta["teks_paket"])]
    with key_tab:
        st.text(meta["kunci_teks"])

    analysis_tab = tabs[len(meta["teks_paket"]) + 1]
    with analysis_tab:
        st.subheader("Proses Matematika — Cakupan Topik (k/N)")
        for topik, k, n, c_val, rasio in meta["stats"]:
            col_a, col_b = st.columns([3, 2])
            col_a.write(f"**{topik}** — {k}/{n} soal")
            col_b.progress(min(max(float(rasio), 0.0), 1.0),
                           text=f"{rasio:.0%} | C = {fmt_val(c_val)}")

        k_fakt = fmt_val(fak(meta["K"])) if meta["K"] <= 20 else f"{fak(meta['K']):.3e}"
        st.markdown("#### Ringkasan perhitungan")
        st.code(
            f"Seed reproduksi          : {meta['seed']}\n"
            f"Permutasi urutan (K!)    : {meta['K']}! = {k_fakt}\n"
            f"Aturan perkalian (total) : {meta['total']:.3e} paket unik\n"
            f"Peluang 2 paket sama     : {meta['peluang_sama']:.3e}\n"
            f"Ekspektasi soal sama     : {meta['ekspektasi']:.2f} butir per pasangan paket",
            language="text",
        )

    correction_tab = tabs[len(meta["teks_paket"]) + 2]
    with correction_tab:
        st.subheader("Koreksi Jawaban Mahasiswa")
        kode_tersedia = [kode_paket(i) for i in range(meta["n_paket"])]
        kode_target = st.selectbox("Kode Paket", kode_tersedia)
        jawaban_raw = st.text_area(
            "Jawaban mahasiswa (pisahkan dengan koma)",
            placeholder="Contoh: A, B, C, D, A",
            height=120,
        )
        if st.button("Hitung Skor", key="hitung_skor"):
            try:
                jawaban = jawaban_raw.replace("\n", ",").split(",")
                benar, total, nilai = hitung_skor_paket(meta, kode_target, jawaban)
                st.success(f"Skor Paket {kode_target}: {benar}/{total} benar | Nilai: {nilai:.2f}")
            except ValueError as e:
                st.error(str(e))

    st.divider()
    st.subheader("2. OUTPUT — Unduh Hasil")
    txt_body = (
        "\n\n".join(f"=== PAKET {k} ===\n{t}" for k, t in meta["teks_paket"])
        + "\n\n"
        + meta["kunci_teks"]
    )
    import io
    csv_buffer = io.StringIO()
    if meta["csv_rows"]:
        writer = csv.DictWriter(csv_buffer, fieldnames=list(meta["csv_rows"][0].keys()))
        writer.writeheader()
        writer.writerows(meta["csv_rows"])

    d1, d2, d3, d4 = st.columns(4)
    d1.download_button(
        "⬇️ Kunci Jawaban TXT",
        data=meta["kunci_teks"].encode("utf-8"),
        file_name=f"kunci_seed_{meta['seed']}.txt",
        mime="text/plain",
        use_container_width=True,
    )
    d2.download_button(
        "⬇️ Semua Paket TXT",
        data=txt_body.encode("utf-8"),
        file_name=f"paket_soal_seed_{meta['seed']}.txt",
        mime="text/plain",
        use_container_width=True,
    )
    d3.download_button(
        "⬇️ Data CSV",
        data=csv_buffer.getvalue().encode("utf-8-sig"),
        file_name=f"paket_soal_seed_{meta['seed']}.csv",
        mime="text/csv",
        use_container_width=True,
    )
    d4.download_button(
        "⬇️ Versi HTML",
        data=render_html(meta).encode("utf-8"),
        file_name=f"paket_soal_seed_{meta['seed']}.html",
        mime="text/html",
        use_container_width=True,
    )

st.caption("SoalPaket — Generator Paket Soal Matematika Diskrit")
