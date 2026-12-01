from core import LAYANAN, STATUS, format_rupiah


def input_angka(pesan, tipe=int, minimal=1):
    while True:
        try:
            nilai = tipe(input(pesan))
            if nilai < minimal:
                print(f"Minimal {minimal}.")
                continue
            return nilai
        except ValueError:
            print("Input harus berupa angka.")


def tampil_menu():
    print("\n===== JHR LAUNDRY - KASIR =====")
    print("1. Transaksi baru")
    print("2. Daftar transaksi")
    print("3. Ubah status cucian")
    print("4. Cari transaksi")
    print("5. Laporan harian")
    print("0. Keluar")
    return input("Pilih menu: ").strip()


def tampil_layanan():
    print("\nLayanan:")
    for k, v in LAYANAN.items():
        print(f" {k}. {v['nama']:<16} {format_rupiah(v['harga'])}/{v['satuan']}")


def tampil_struk(trx):
    garis = "=" * 36
    print(garis)
    print("           JHR LAUNDRY")
    print("  Bersih, Wangi, Rapi Setiap Hari")
    print(garis)
    print(f"No      : {trx['id']}")
    print(f"Tanggal : {trx['tanggal']}")
    print(f"Nama    : {trx['nama']} ({trx['hp']})")
    print("-" * 36)
    print(f"{trx['layanan']} x {trx['jumlah']} {trx['satuan']}")
    print(f"Subtotal      : {format_rupiah(trx['subtotal'])}")
    if trx["express"]:
        print(f"Express (+30%): {format_rupiah(trx['biaya_express'])}")
    if trx["diskon"]:
        print(f"Diskon (10%)  : -{format_rupiah(trx['diskon'])}")
    print(f"TOTAL         : {format_rupiah(trx['total'])}")
    print(f"Bayar         : {format_rupiah(trx['bayar'])}")
    print(f"Kembalian     : {format_rupiah(trx['kembalian'])}")
    print(f"Status        : {trx['status']}")
    print(garis)


def tampil_daftar(daftar):
    if not daftar:
        print("Tidak ada data.")
        return
    print(f"\n{'ID':<8}{'Tanggal':<18}{'Nama':<14}{'Total':<13}Status")
    print("-" * 60)
    for t in daftar:
        print(f"{t['id']:<8}{t['tanggal']:<18}{t['nama'][:12]:<14}"
              f"{format_rupiah(t['total']):<13}{t['status']}")


def tampil_pilihan_status():
    print("Status:", ", ".join(f"{i + 1}.{s}" for i, s in enumerate(STATUS)))


def tampil_laporan(lap):
    print(f"\n--- LAPORAN HARIAN ({lap['tanggal']}) ---")
    print(f"Jumlah transaksi : {lap['jumlah']}")
    print(f"Total pendapatan : {format_rupiah(lap['pendapatan'])}")
    for status, n in lap["per_status"].items():
        print(f"  {status:<9}: {n}")