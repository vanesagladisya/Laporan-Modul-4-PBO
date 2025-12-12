class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    def __len__(self):
        return len(self.nama)

    def __eq__(self, other):
        if not isinstance(other, Mahasiswa):
            return False
        return self.nilai == other.nilai


# ================================
# Contoh penggunaan lengkap
# ================================
m1 = Mahasiswa("Pouster", 80)
m2 = Mahasiswa("Ahmad", 90)
m3 = Mahasiswa("Citra", 90)

print("=== Representasi String ===")
print(m1)
print(m2)
print(m3)

print("\n=== Perbandingan Kesetaraan (==) ===")
print("m2 == m3 ?", m2 == m3)  # True
print("m1 == m2 ?", m1 == m2)  # False

print("\n=== Operasi Matematika ===")
print("m1 + m2 =", m1 + m2)
print("m2 * 2 =", m2 * 2)

print("\n=== Panjang Nama ===")
print("len(m1):", len(m1))
print("len(m2):", len(m2))

print("\n=== Sorting Berdasarkan Nilai ===")
list_mhs = [m1, m2, m3]
sorted_list = sorted(list_mhs, key=lambda x: x.nilai)

for m in sorted_list:
    print(m)
