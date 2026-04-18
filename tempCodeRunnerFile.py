daftar_nilai = []

def tambah_nilai(nilai):
    daftar_nilai.append(nilai)

def hitung_rata_rata():
    if len(daftar_nilai) == 0:
        return 0
    return sum(daftar_nilai) 

def cari_tertinggi():
    return max(daftar_nilai) if daftar_nilai else None

def cari_terendah():
    return min(daftar_nilai) if daftar_nilai else None

def tampilkan_nilai():
    print("\n=== DAFTAR NILAI MAHASISWA ===")
    for i, nilai in enumerate(daftar_nilai, start=1):
        print(f"{i}. {nilai}")

print(" === input nilai mahasiswa ====")
n=int(input("masukkan jumlah mahasiswa :"))

for i in range(n):
    nilai=float(input(f"nilai mahasiswa ke -{i+1}: "))
    tambah_nilai(nilai)
tampilkan_nilai()
print(f"\nNilai rata rata:{hitung_rata_rata():.2f}")
print(f"\nNilai tertinggi:{cari_tertinggi():.2f}") 
print(f"\nNilai terendah:{cari_terendah():.2f}")    

