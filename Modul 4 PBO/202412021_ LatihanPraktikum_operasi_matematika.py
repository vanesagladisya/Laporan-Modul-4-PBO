def operasi():
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()

    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        # b. Validasi input kosong
        if pilihan == "" or x == "" or y == "":
            raise ValueError("Anda menekan Enter / input kosong. Mohon isi semua field dengan benar.")

        a = float(x)
        b = float(y)

        # c. Validasi angka harus positif
        if a < 0 or b < 0:
            raise ValueError("Hanya angka positif yang diperbolehkan. Angka negatif tidak diterima.")

        # operasi
        if pilihan == "1":
            hasil = a / b
        elif pilihan == "2":
            hasil = a * b
        else:
            raise ValueError("Pilihan operasi tidak valid. Gunakan 1 atau 2.")

    except ValueError as ve:
        print("Input salah:", ve)

    except ZeroDivisionError:
        print("Penyebut tidak boleh nol pada operasi pembagian!")

    except Exception as e:
        print("Terjadi kesalahan:", e)

    else:
        # d. Hanya tampil jika tidak ada exception
        print(f"Hasil operasi: {hasil}")

    finally:
        # e. Selalu tampil
        print("Selesai memproses input.")


if __name__ == "__main__":
    operasi()
