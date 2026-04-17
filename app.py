STATUS_TERSEDIA = "tersedia"
STATUS_DIPINJAM = "dipinjam"

class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis
        self.status = STATUS_TERSEDIA

class Anggota:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

class Perpustakaan:
    def __init__(self):
        self.daftar_buku = []
        self.daftar_anggota = []

    def tambah_buku(self, judul, penulis):
        buku = Buku(judul, penulis)
        self.daftar_buku.append(buku)

    def tambah_anggota(self, nama, nim):
        anggota = Anggota(nama, nim)
        self.daftar_anggota.append(anggota)

    def cari_buku(self, judul):
        for buku in self.daftar_buku:
            if buku.judul == judul:
                return buku
        return None

    def pinjam_buku(self, nim, judul):
        buku = self.cari_buku(judul)

        if buku is None:
            print("Buku tidak ditemukan")
            return

        if buku.status == STATUS_DIPINJAM:
            print("Buku sudah dipinjam")
            return

        buku.status = STATUS_DIPINJAM
        print("Berhasil meminjam buku")