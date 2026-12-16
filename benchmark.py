"""Fungsi pengukuran waktu eksekusi dan penggunaan memori."""
import time
import tracemalloc

def ukur(fungsi, *args, ulang=5, **kwargs):
    """Mengukur median waktu (ms), memori puncak (MB), dan hasil fungsi."""
    daftar_waktu = []

    for _ in range(ulang):
        mulai = time.perf_counter()
        hasil = fungsi(*args, **kwargs)
        daftar_waktu.append((time.perf_counter() - mulai) * 1000)

        if daftar_waktu[-1] > 2000:
            break

    tracemalloc.start()
    fungsi(*args, **kwargs)
    memori = tracemalloc.get_traced_memory()[1] / 1024 ** 2
    tracemalloc.stop()

    return sorted(daftar_waktu)[len(daftar_waktu) // 2], memori, hasil
