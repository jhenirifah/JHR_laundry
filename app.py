import core
import view


def transaksi_baru(data):
    print("\n--- TRANSAKSI BARU ---")
    nama = input("Nama pelanggan : ").strip() or "Umum"
    hp = input("No. HP         : ").strip() or "-"
    view.tampil_layanan()
    pilihan = input("Pilih layanan  : ").strip()
    if pilihan not in core.LAYANAN:
        print("Layanan tidak valid.")
        return
    satuan = core.LAYANAN[pilihan]["satuan"]
    jumlah = view.input_angka(f"Jumlah ({satuan}) : ", float, 0.1)
    express = input("Express? (y/n)  : ").lower() == "y"
    while True:
        bayar = view.input_angka("Uang bayar     : Rp", int, 0)
        try:
            trx = core.buat_transaksi(data, nama, hp, pilihan, jumlah, express, bayar)
            break
        except ValueError as e:
            print(e)
    core.simpan_data(data)
    print()
    view.tampil_struk(trx)


def ubah_status(data):
    id_trx = input("ID transaksi : ")
    view.tampil_pilihan_status()
    n = view.input_angka("Pilih status : ", int, 1)
    if n > len(core.STATUS):
        print("Pilihan tidak valid.")
        return
    if core.ubah_status(data, id_trx, core.STATUS[n - 1]):
        core.simpan_data(data)
        print("Status berhasil diubah.")
    else:
        print("ID tidak ditemukan.")


def jalankan():
    data = core.muat_data()
    while True:
        pilih = view.tampil_menu()
        if pilih == "1":
            transaksi_baru(data)
        elif pilih == "2":
            view.tampil_daftar(data)
        elif pilih == "3":
            ubah_status(data)
        elif pilih == "4":
            view.tampil_daftar(core.cari_transaksi(data, input("ID / nama: ")))
        elif pilih == "5":
            view.tampil_laporan(core.laporan_harian(data))
        elif pilih == "0":
            print("Terima kasih telah memakai JHR Laundry!")
            break
        else:
            print("Menu tidak valid.")