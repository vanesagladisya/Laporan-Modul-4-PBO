class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass

class UmurTerlaluMudaError(Exception):
    """Kesalahan jika umur terlalu muda (<5 tahun)."""
    pass

class UmurTerlaluTuaError(Exception):
    """Kesalahan jika umur terlalu tua (>100 tahun)."""
    pass

class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur tidak cukup untuk membuat akun."""
    pass

def set_umur(umur):
    """Validasi umur antara 5 hingga 100 tahun."""
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda! Minimal 5 tahun.")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua! Maksimal 100 tahun.")
    return umur

def daftar_akun(umur):
    """Hanya menerima pendaftaran akun untuk umur 18 tahun ke atas."""
    if umur < 18:
        raise AkunTidakDiizinkanError("Umur kurang dari 18 tahun. Tidak dapat membuat akun.")
    print("Pendaftaran akun berhasil untuk umur:", umur)

if __name__ == "__main__":
    while True:
        try:
            input_text = input("Masukkan umur: ").strip()
            if input_text == "":
                print("Input tidak boleh kosong!")
                continue
            u = int(input_text)
            umur = set_umur(u)
            daftar_akun(umur)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except UmurTidakValidError as e:
            print(e)
        except UmurTerlaluMudaError as e:
            print(e)
        except UmurTerlaluTuaError as e:
            print(e)
        except AkunTidakDiizinkanError as e:
            print(e)
        else:
            # Berhenti loop jika semua validasi berhasil
            break
