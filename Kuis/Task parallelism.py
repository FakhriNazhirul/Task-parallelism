import threading
import time

# DATASET (shared)
data_angka = [i for i in range(1, 16)]   

# TASK 1 — Total Penjumlahan
def proses_total(data, hasil, lock):
    nama = threading.current_thread().name
    print(f"[{nama}] Mulai hitung TOTAL")
    total = sum(data)
    time.sleep(0.05)
    with lock:
        hasil["total"] = total
    print(f"[{nama}] Selesai → TOTAL = {total}")
                                    
# TASK 2 — Rata-rata
def proses_rata(data, hasil, lock):
    nama = threading.current_thread().name
    print(f"[{nama}] Mulai hitung RATA-RATA")
    rata = sum(data) / len(data)
    time.sleep(0.07)
    with lock:
        hasil["rata"] = rata
    print(f"[{nama}] Selesai → RATA = {rata:.2f}")

def proses_minimum(data, hasil, lock):
    nama = threading.current_thread().name
    print(f"[{nama}] Mulai cari MINIMUM")
    minimum = min(data)
    time.sleep(0.03)
    with lock:
        hasil["min"] = minimum
    print(f"[{nama}] Selesai → MIN = {minimum}")

# TASK 4 — Variansi
def proses_variansi(data, hasil, lock):
    nama = threading.current_thread().name
    print(f"[{nama}] Mulai hitung VARIANSI")
    mean = sum(data) / len(data)
    variansi = sum((x - mean) ** 2 for x in data) / len(data)
    time.sleep(0.09)
    with lock:
        hasil["var"] = variansi
    print(f"[{nama}] Selesai → VARIANSI = {variansi:.4f}")

# TASK 5 — Bilangan Genap
def proses_genap(data, hasil, lock):
    nama = threading.current_thread().name
    print(f"[{nama}] Mulai filter GENAP")
    genap = [x for x in data if x % 2 == 0]
    time.sleep(0.04)
    with lock:
        hasil["genap"] = genap
    print(f"[{nama}] Selesai → GENAP = {genap}")
# MAIN PROGRAM
if __name__ == "__main__":
    print("=" * 55)
    print("   TASK PARALLELISM (VERSI MODIFIKASI)")
    print(f"   Dataset : {data_angka}")
    print("=" * 55)

    hasil = {}
    lock = threading.Lock()

    # Membuat thread (task berbeda)
    threads = [
        threading.Thread(target=proses_total,    args=(data_angka, hasil, lock), name="T-Total"),
        threading.Thread(target=proses_rata,     args=(data_angka, hasil, lock), name="T-Rata"),
        threading.Thread(target=proses_minimum,  args=(data_angka, hasil, lock), name="T-Min"),
        threading.Thread(target=proses_variansi, args=(data_angka, hasil, lock), name="T-Var"),
        threading.Thread(target=proses_genap,    args=(data_angka, hasil, lock), name="T-Genap"),
    ]

    mulai = time.perf_counter()

    # Jalankan semua thread
    for t in threads:
        t.start()

    # Tunggu selesai
    for t in threads:
        t.join()

    selesai = time.perf_counter()

    # ─────────────────────────────────────────────────────
    # OUTPUT AKHIR
    # ─────────────────────────────────────────────────────
    print("\n" + "=" * 55)
    print("   HASIL AKHIR")
    print("=" * 55)
    print(f"   TOTAL    : {hasil['total']}")
    print(f"   RATA     : {hasil['rata']:.2f}")
    print(f"   MINIMUM  : {hasil['min']}")
    print(f"   VARIANSI : {hasil['var']:.4f}")
    print(f"   GENAP    : {hasil['genap']}")
    print(f"\n   Waktu eksekusi : {selesai - mulai:.4f} detik")
    print("=" * 55)