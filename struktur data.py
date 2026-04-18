antrian=["budi","sari","dian","eko"]
print("pelanggan pertama :", antrian[0])
print("pelanggan terakhir :", antrian[1])
print("pelanggan ke-3 :", antrian [2])
print("jumlah antrian :", len(antrian))

print("\nDaftar antrian :" )
for i, nama in enumerate(antrian):
    print(f"[{i}] {nama}")
print("\nApakah sari ada di antrian? ", "sari" in antrian) 
print("\nApakah tono ada di antrian? ", "tono" in antrian) 
print(antrian[1:])
print(antrian[1:3]) 

antrian.append("jali")
print(antrian)

antrian.insert(0 ,"gigih")
print(antrian)


teman=["saya baik"]
antrian.extend(teman)
print(antrian)

genap=[x for x in range(10) if x%2 == 0]
print(genap)
kuadrat=[x**2 in range(1,6)]
print(kuadrat)