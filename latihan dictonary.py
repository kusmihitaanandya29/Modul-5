# a. Membuat class Pelanggan
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.id_pelanggan} - {self.nama} ({self.email})"


# b. Membuat dictionary objek pelanggan (id sebagai key)
data_pelanggan = {
    "PL001": Pelanggan("PL001", "elin", "elin@gmail.com"),
    "PL002": Pelanggan("PL002", "nuri", "nuri@gmail.com"),
    "PL003": Pelanggan("PL003", "cika", "cika@gmail.com")
}


# c. Fungsi menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(data, pelanggan):
    data[pelanggan.id_pelanggan] = pelanggan
    print("Pelanggan berhasil ditambahkan")


def hapus_pelanggan(data, id_pelanggan):
    if id_pelanggan in data:
        del data[id_pelanggan]
        print("Pelanggan berhasil dihapus")
    else:
        print("Pelanggan tidak ditemukan")


def cari_pelanggan(data, id_pelanggan):
    if id_pelanggan in data:
        return data[id_pelanggan]
    else:
        return None


# Contoh penggunaan fungsi
print("=== Data Pelanggan Awal ===")
for p in data_pelanggan.values():
    print(p.info())

print("\n=== Tambah Pelanggan ===")
p4 = Pelanggan("PL004", "Dewi", "dewi@gmail.com")
tambah_pelanggan(data_pelanggan, p4)

print("\n=== Cari Pelanggan ===")
hasil = cari_pelanggan(data_pelanggan, "PL002")
if hasil:
    print(hasil.info())
else:
    print("Pelanggan tidak ditemukan")

print("\n=== Hapus Pelanggan ===")
hapus_pelanggan(data_pelanggan, "PL001")

print("\n=== Data Pelanggan Akhir ===")
for p in data_pelanggan.values():
    print(p.info())