"""Daftar tugas CLI: tambah, lihat, dan hapus tugas (tersimpan ke JSON)."""

import json
import os

BERKAS = "todo.json"


def muat():
    if not os.path.exists(BERKAS):
        return []
    try:
        with open(BERKAS, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def simpan(tugas):
    with open(BERKAS, "w", encoding="utf-8") as f:
        json.dump(tugas, f, ensure_ascii=False, indent=2)


def tampilkan(tugas):
    if not tugas:
        print("Belum ada tugas.")
        return
    for nomor, isi in enumerate(tugas, start=1):
        print(f"{nomor}. {isi}")


def main():
    tugas = muat()
    print("=== Daftar Tugas ===")
    while True:
        print("\n1. Tambah  2. Lihat  3. Hapus  4. Keluar")
        pilihan = input("Pilih menu (1-4): ").strip()
        if pilihan == "1":
            isi = input("Tugas baru: ").strip()
            if isi:
                tugas.append(isi)
                simpan(tugas)
                print("Tugas ditambahkan.")
        elif pilihan == "2":
            tampilkan(tugas)
        elif pilihan == "3":
            tampilkan(tugas)
            try:
                nomor = int(input("Nomor tugas yang dihapus: "))
                dihapus = tugas.pop(nomor - 1)
                simpan(tugas)
                print(f"Dihapus: {dihapus}")
            except (ValueError, IndexError):
                print("Nomor tidak valid.")
        elif pilihan == "4":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak dikenal, coba lagi.")


if __name__ == "__main__":
    main()
