"""Algoritma pemilihan barang: Dynamic Programming dan Backtracking."""
import sys
import time

class Habis(Exception):
    """Exception ketika batas waktu Backtracking tercapai."""
    pass

def dp(items, kapasitas):
    """Knapsack menggunakan Dynamic Programming dengan tabel 2D."""
    n = len(items)
    tabel = [[0] * (kapasitas + 1)]

    for i in range(1, n + 1):
        berat = items[i - 1][1]
        nilai = items[i - 1][2]
        baris_sebelumnya = tabel[i - 1]
        baris = baris_sebelumnya[:]

        for c in range(berat, kapasitas + 1):
            nilai_baru = baris_sebelumnya[c - berat] + nilai
            if nilai_baru > baris[c]:
                baris[c] = nilai_baru

        tabel.append(baris)

    dipilih = []
    sisa = kapasitas
    for i in range(n, 0, -1):
        if tabel[i][sisa] != tabel[i - 1][sisa]:
            dipilih.append(items[i - 1][0])
            sisa -= items[i - 1][1]

    return tabel[n][kapasitas], dipilih, 0

def backtracking(items, kapasitas, batas_detik=10.0,
                 pakai_batas_atas=True, pakai_aturan=True):
    """Knapsack Backtracking dengan batas atas dan aturan pasangan barang."""
    kepadatan = lambda item: item[2] / item[1]
    semua_id = {item[0] for item in items}

    butuh = {
        a: m for a, _, _, m, _ in items
        if m and pakai_aturan
    }
    prasyarat = set(butuh.values())

    urut = sorted(
        items,
        key=lambda item: (item[0] not in prasyarat, -kepadatan(item))
    )
    n = len(urut)
    k = sum(item[0] in prasyarat for item in urut)
    awal = [
        sorted(urut[i:], key=kepadatan, reverse=True)
        for i in range(k)
    ]

    larang = {}
    if pakai_aturan:
        for a, _, _, _, f in items:
            if f in semua_id:
                larang.setdefault(a, set()).add(f)
                larang.setdefault(f, set()).add(a)

    status = {}
    dipilih = []
    terbaik = [0, []]
    kedalaman_maks = [0]
    jumlah_panggilan = [0]
    waktu_mulai = time.perf_counter()

    def batas_atas(i, sisa, nilai_sekarang):
        """Relaksasi knapsack pecahan untuk menghitung batas atas."""
        daftar, j = (awal[i], 0) if i < k else (urut, i)
        jumlah = len(daftar)

        while j < jumlah and daftar[j][1] <= sisa:
            sisa -= daftar[j][1]
            nilai_sekarang += daftar[j][2]
            j += 1

        if j < jumlah:
            nilai_sekarang += sisa * daftar[j][2] / daftar[j][1]

        return nilai_sekarang

    def coba(i, berat, nilai):
        kedalaman_maks[0] = max(kedalaman_maks[0], i + 1)
        jumlah_panggilan[0] += 1

        if (jumlah_panggilan[0] % 512 == 0
                and time.perf_counter() - waktu_mulai > batas_detik):
            raise Habis

        if nilai > terbaik[0]:
            terbaik[0], terbaik[1] = nilai, dipilih[:]

        if i == n:
            return

        if (pakai_batas_atas
                and int(batas_atas(i, kapasitas - berat, nilai)) <= terbaik[0]):
            return

        a, w, v = urut[i][:3]

        # Cabang 1: barang diambil.
        if (
            berat + w <= kapasitas
            and not any(status.get(f) for f in larang.get(a, ()))
            and (a not in butuh or status.get(butuh[a]))
        ):
            status[a] = True
            dipilih.append(a)
            coba(i + 1, berat + w, nilai + v)
            dipilih.pop()
            del status[a]

        # Cabang 2: barang ditolak.
        status[a] = False
        coba(i + 1, berat, nilai)
        del status[a]

    batas_recursion_lama = sys.getrecursionlimit()
    sys.setrecursionlimit(max(batas_recursion_lama, n + 200))
    tuntas = True

    try:
        coba(0, 0, 0)
    except Habis:
        tuntas = False
    finally:
        sys.setrecursionlimit(batas_recursion_lama)

    return terbaik[0], terbaik[1], kedalaman_maks[0], tuntas
