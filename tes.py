def kalkulator():
    print("Kalkulator Python")
    print("Operasi: +, -, *, /")

    try:
        angka1 = float(input("Masukkan angka pertama: "))
        operator = input("Masukkan operator (+, -, *, /): ").strip()
        angka2 = float(input("Masukkan angka kedua: "))

        if operator == "+":
            hasil = angka1 + angka2
        elif operator == "-":
            hasil = angka1 - angka2
        elif operator == "*":
            hasil = angka1 * angka2
        elif operator == "/":
            if angka2 == 0:
                print("Error: Tidak bisa membagi dengan nol.")
                return
            hasil = angka1 / angka2
        else:
            print("Error: Operator tidak valid.")
            return

        print(f"Hasil: {hasil}")
    except ValueError:
        print("Error: Masukkan angka yang valid.")


if __name__ == "__main__":
    kalkulator()
