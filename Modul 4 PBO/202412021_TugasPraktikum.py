from abc import ABC, abstractmethod

# ================================
# 1. Abstraction Class
# ================================
class Pengguna(ABC):
    """Abstract class Pengguna"""
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        """Method abstrak yang harus diimplementasikan di turunan"""
        pass

# ================================
# 2. Turunan: Member dengan Special Methods
# ================================
class Member(Pengguna):
    """Class Member turunan Pengguna"""
    def __init__(self, nama, poin):
        super().__init__(nama)
        self.poin = poin

    # Implementasi method abstrak
    def akses(self):
        print(f"Member {self.nama} memiliki hak akses member.")

    # Special Methods
    def __str__(self):
        return f"Member: {self.nama} – Poin: {self.poin}"

    def __add__(self, other):
        if isinstance(other, Member):
            return self.poin + other.poin
        return NotImplemented

    def __len__(self):
        return len(self.nama)

# ================================
# 4. Custom Exception
# ================================
class PoinTidakValidError(Exception):
    """Kesalahan jika poin negatif"""
    pass

# ================================
# Fungsi input poin dengan validasi
# ================================
def input_poin(nama):
    while True:
        try:
            poin_input = input(f"Masukkan poin untuk {nama}: ").strip()
            if poin_input == "":
                print("Input tidak boleh kosong!")
                continue
            poin = int(poin_input)
            if poin < 0:
                raise PoinTidakValidError("Poin tidak boleh negatif!")
            return poin
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except PoinTidakValidError as e:
            print(e)

# ================================
# Program Utama
# ================================
def main():
    print("=== Program OOP Sederhana: Member ===")
    # Membuat 2 objek Member
    nama1 = input("Masukkan nama member 1: ").strip()
    poin1 = input_poin(nama1)
    m1 = Member(nama1, poin1)

    nama2 = input("Masukkan nama member 2: ").strip()
    poin2 = input_poin(nama2)
    m2 = Member(nama2, poin2)

    # ================================
    # Menampilkan hasil
    # ================================
    print("\n--- Info Member ---")
    print(m1)
    print(m2)

    print("\n--- Hak Akses ---")
    m1.akses()
    m2.akses()

    print("\n--- Operasi Special Methods ---")
    print(f"Jumlah poin kedua member: {m1 + m2}")
    print(f"Panjang nama member 1: {len(m1)}")
    print(f"Panjang nama member 2: {len(m2)}")

if __name__ == "__main__":
    main()
