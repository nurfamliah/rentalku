"""Presentation Layer: menerima input dan menampilkan hasil di terminal."""

from backend.business_logic.exceptions import DomainError
from backend.business_logic.service import RentalService
from backend.data_access.repository import MemoryRepository

MENU = """
===== RentalKu =====
1. Lihat kendaraan
2. Detail kendaraan
3. Tambah kendaraan
4. Ubah kendaraan
5. Hapus kendaraan
6. Kurangi unit
7. Sewa kendaraan
8. Kembalikan kendaraan
9. Lihat penyewaan
0. Keluar"""


def tampil(k):
    print(f"[{k['id']}] {k['nama']} ({k['jenis']}) - "
          f"Rp{k['harga_per_hari']:,}/hari - unit: {k['jumlah_unit']}")


def input_kendaraan():
    return (input("Nama: "), input("Jenis (MOBIL/MOTOR): "),
            int(input("Harga per hari: ")), int(input("Jumlah unit: ")))


def jalankan(pilihan, service):
    if pilihan == "1":
        for k in service.daftar_kendaraan():
            tampil(k)
    elif pilihan == "2":
        tampil(service.detail_kendaraan(int(input("ID kendaraan: "))))
    elif pilihan == "3":
        tampil(service.tambah_kendaraan(*input_kendaraan()))
    elif pilihan == "4":
        id_kendaraan = int(input("ID kendaraan: "))
        tampil(service.ubah_kendaraan(id_kendaraan, *input_kendaraan()))
    elif pilihan == "5":
        service.hapus_kendaraan(int(input("ID kendaraan: ")))
        print("Kendaraan dihapus")
    elif pilihan == "6":
        tampil(service.kurangi_unit(int(input("ID kendaraan: ")),
                                    int(input("Jumlah dikurangi: "))))
    elif pilihan == "7":
        s = service.sewa(int(input("ID kendaraan: ")), input("Nama penyewa: "),
                         int(input("Lama sewa (hari): ")))
        print(f"Sewa #{s['id']} berhasil. Total: Rp{s['total_biaya']:,}")
    elif pilihan == "8":
        service.kembalikan(int(input("ID penyewaan: ")))
        print("Kendaraan sudah dikembalikan")
    elif pilihan == "9":
        for s in service.daftar_sewa():
            print(f"[{s['id']}] {s['penyewa']} - kendaraan {s['id_kendaraan']} - "
                  f"{s['lama_hari']} hari - Rp{s['total_biaya']:,} - {s['status']}")
    else:
        print("Pilihan tidak tersedia")


def main():
    service = RentalService(MemoryRepository(), MemoryRepository())
    service.tambah_kendaraan("Toyota Avanza", "MOBIL", 350000, 3)
    service.tambah_kendaraan("Honda Beat", "MOTOR", 80000, 1)

    while True:
        try:
            print(MENU)
            pilihan = input("Pilih: ").strip()
            if pilihan == "0":
                break
            jalankan(pilihan, service)
        except DomainError as error:
            print(f"[ERROR] {type(error).__name__}: {error}")
        except ValueError:
            print("[ERROR] Input angka tidak valid")
        except (KeyboardInterrupt, EOFError):
            break
    print("Sampai jumpa")


if __name__ == "__main__":
    main()
