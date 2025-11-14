class Kamar:
    def __init__(self, nomor, tipe, harga):
        self.nomorKamar = nomor
        self.tipeKamar = tipe
        self.hargaPerMalam = harga
        self.status = "Tersedia"

    def tampilkanDetail(self):
        print(f"Kamar {self.nomorKamar} - {self.tipeKamar} - Rp{self.hargaPerMalam} ({self.status})")


class Tamu:
    def __init__(self, id_tamu, nama, no_telp):
        self.idTamu = id_tamu
        self.nama = nama
        self.noTelepon = no_telp

    def pesanKamar(self, kamar):
        if kamar.status == "Tersedia":
            kamar.status = "Dipesan"
            print(f"{self.nama} berhasil memesan kamar {kamar.nomorKamar}")
        else:
            print(f"Maaf, kamar {kamar.nomorKamar} sudah dipesan.")


class Pemesanan:
    def __init__(self, id_pemesanan, tamu, kamar, hari):
        self.idPemesanan = id_pemesanan
        self.tamu = tamu
        self.kamar = kamar
        self.hari = hari
        self.totalHarga = kamar.hargaPerMalam * hari

    def tampilkanPemesanan(self):
        print(f"\nPemesanan #{self.idPemesanan}")
        print(f"Nama Tamu     : {self.tamu.nama}")
        print(f"Kamar Dipesan : {self.kamar.nomorKamar} ({self.kamar.tipeKamar})")
        print(f"Lama Menginap : {self.hari} malam")
        print(f"Total Harga   : Rp{self.totalHarga}\n")


class Pembayaran:
    def __init__(self, id_bayar, jumlah, metode):
        self.idPembayaran = id_bayar
        self.jumlahBayar = jumlah
        self.metode = metode

    def prosesBayar(self):
        print(f"Pembayaran sebesar Rp{self.jumlahBayar} dengan {self.metode} berhasil dilakukan!\n")


# ======== SIMULASI PROGRAM ========
# Buat beberapa kamar
kamar1 = Kamar(101, "Deluxe", 500000)
kamar2 = Kamar(102, "Superior", 350000)

# Tampilkan detail kamar
print("=== Detail Kamar ===")
kamar1.tampilkanDetail()
kamar2.tampilkanDetail()

# Buat tamu
tamu1 = Tamu(1, "Dian ps", "082178120830")

# Tamu memesan kamar
tamu1.pesanKamar(kamar1)

# Buat pemesanan
pesanan1 = Pemesanan(1001, tamu1, kamar1, 3)
pesanan1.tampilkanPemesanan()

# Lakukan pembayaran
bayar1 = Pembayaran(5001, pesanan1.totalHarga, "Transfer Bank")
bayar1.prosesBayar()

# Cek status kamar setelah dipesan
print("=== Status Kamar Setelah Dipesan ===")
kamar1.tampilkanDetail()
kamar2.tampilkanDetail()
