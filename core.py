import json
import os
from datetime import datetime

FILE_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_laundry.json")

LAYANAN = {
    "1": {"nama": "Cuci Kering", "harga": 5000, "satuan": "kg"},
    "2": {"nama": "Cuci + Setrika", "harga": 7000, "satuan": "kg"},
    "3": {"nama": "Setrika Saja", "harga": 4000, "satuan": "kg"},
    "4": {"nama": "Dry Clean", "harga": 15000, "satuan": "pcs"},
}

STATUS = ["Proses", "Selesai", "Diambil"]
BIAYA_EXPRESS = 0.30     # +30% untuk layanan express
MIN_DISKON = 100000      # subtotal minimal untuk dapat diskon
PERSEN_DISKON = 0.10     # diskon 10%


# ---------- Penyimpanan ----------
def muat_data():
    if not os.path.exists(FILE_DATA):
        return []
    try:
        with open(FILE_DATA, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def simpan_data(data):
    with open(FILE_DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# ---------- Utilitas ----------
def buat_id(data):
    return f"TRX{len(data) + 1:03d}"


def format_rupiah(angka):
    return "Rp{:,}".format(int(angka)).replace(",", ".")


# ---------- Logika kasir ----------
def hitung_total(layanan_id, jumlah, express=False):
    harga = LAYANAN[layanan_id]["harga"]
    subtotal = harga * jumlah
    biaya_express = subtotal * BIAYA_EXPRESS if express else 0
    diskon = (subtotal + biaya_express) * PERSEN_DISKON if subtotal >= MIN_DISKON else 0
    total = subtotal + biaya_express - diskon
    return {
        "subtotal": round(subtotal),
        "biaya_express": round(biaya_express),
        "diskon": round(diskon),
        "total": round(total),
    }


def buat_transaksi(data, nama, hp, layanan_id, jumlah, express, bayar):
    hasil = hitung_total(layanan_id, jumlah, express)
    if bayar < hasil["total"]:
        raise ValueError("Uang bayar kurang dari total.")
    trx = {
        "id": buat_id(data),
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "nama": nama,
        "hp": hp,
        "layanan": LAYANAN[layanan_id]["nama"],
        "satuan": LAYANAN[layanan_id]["satuan"],
        "jumlah": jumlah,
        "express": express,
        **hasil,
        "bayar": bayar,
        "kembalian": bayar - hasil["total"],
        "status": STATUS[0],
    }
    data.append(trx)
    return trx


def ubah_status(data, id_trx, status_baru):
    for trx in data:
        if trx["id"].upper() == id_trx.upper():
            trx["status"] = status_baru
            return True
    return False


def cari_transaksi(data, kata):
    kata = kata.lower()
    return [t for t in data if kata in t["id"].lower() or kata in t["nama"].lower()]


def laporan_harian(data):
    hari_ini = datetime.now().strftime("%Y-%m-%d")
    trx_hari = [t for t in data if t["tanggal"].startswith(hari_ini)]
    return {
        "tanggal": hari_ini,
        "jumlah": len(trx_hari),
        "pendapatan": sum(t["total"] for t in trx_hari),
        "per_status": {s: sum(1 for t in trx_hari if t["status"] == s) for s in STATUS},
    }