print("=" * 25 , "KALKULATOR" , "=" * 25)

while True:
    # Input angka diletakkan di dalam loop agar bisa terus mengulang
    try:
        a = float(input("\nANGKA PERTAMA : "))
        b = float(input("ANGKA KEDUA   : "))
    except ValueError:
        print("Error: Masukkan angka yang valid!")
        continue

    print("\nOperator:")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")
    print("5. Keluar")

    op = input("Pilih Operator (1-5): ")

    # Logika perhitungan harus sejajar (indentasi) di dalam while
    if op == "+" or op == "1": 
        print(f"Hasil : {a + b}")
    elif op == "-" or op == "2":
        print(f"Hasil : {a - b}") 
    elif op == "*" or op == "3":
        print(f"Hasil : {a * b}")
    elif op == "/" or op == "4": 
        if b != 0:
            print(f"Hasil : {a / b}")
        else:
            print("Error: Tidak bisa membagi dengan nol!")
    elif op == "5":
        print("Program Selesai. Sampai jumpa!")
        break
    else:
        print("Pilihan Tidak Valid!")
    
    print("-" * 60)