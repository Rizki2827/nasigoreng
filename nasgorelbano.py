#Menu
print("Gerobak Nasi Goreng Elbano")
print(45 * '-')
print('KODE', '       ', 'Menu', '          ', 'Harga')
print(45 * '-')
print('P', '  ', 'Nasi Goreng Pete',  '      ', 'Rp.18000')
print('A', '  ', 'Nasi Goreng Ayam',  '      ', 'Rp.20000')
print('F', '  ', 'Nasi Goreng SeaFood', '   ', 'Rp.25000')
print('S', '  ', 'Nasi Goreng Special', '   ', 'Rp.25000')
print(45 * '-')

banyak = int(input('Masukan Banyak Jumlah : '))
kode = []
banyakpes = []
jenis = []
harga = []
jumlah = []

for i in range(1, banyak + 1):
    print(f"Jenis ke - {i}")
    kode.append(input("Kode Nasgor [P/A/F/S] : "))
    banyakpes.append(int(input("Banyak Potong : ")))

    if kode[i-1] == 'P' or kode[i-1] == 'p':
        jenis.append("Nasi Goreng Pete")
        harga.append(18000)
        jumlah.append(banyakpes[i-1] * 18000)
    
    elif kode[i-1] == 'a' or kode[i-1] == 'a':
        jenis.append("Nasi Goreng Ayam")
        harga.append(20000)
        jumlah.append(banyakpes[i-1] * 20000)
    
    elif kode[i-1] == 'F' or kode[i-1] == 'f':
        jenis.append("Nasi Goreng SeaFood")
        harga.append(25000)
        jumlah.append(banyakpes[i-1] * 25000)

    elif kode[i-1] == 'S' or kode[i-1] == 's':
        jenis.append("Nasi Goreng Special")
        harga.append(25000)
        jumlah.append(banyakpes[i-1] * 25000)    

    else:
        jenis.append('Menu Ga ada')
        harga.append(0)
        jumlah.append(banyakpes[i-1] * 0)    

print("Gerobak Nasi Goreng Elbano")
print(50 * '-')
print("No.  Nama                Harga     Banyak   Jumlah")
print("     Nasi Goreng         Satuan    Beli     Harga")
print(50 * '-')

a = 0
while a < banyak:
    print("%i    %s    %s       %i      %i" % (a+1, jenis[a], harga[a], banyakpes[a], jumlah[a]))
    a = a+1
    
jumlahbay = sum(jumlah)
pjk = jumlahbay * 0.1
total = jumlahbay + pjk

print(50 * '-')

print('Jumlah Bayar Rp.', jumlahbay)
print('Pajak 10%    Rp.', int(pjk))
print('Total Bayar  Rp.', int(total))
