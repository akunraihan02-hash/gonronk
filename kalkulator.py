"""Kalkulator sederhana untuk mencoba Graphify."""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("Tidak bisa membagi dengan nol")
    return a / b


OPERASI = {"+": tambah, "-": kurang, "*": kali, "/": bagi}


def hitung(a, operator, b):
    if operator not in OPERASI:
        raise ValueError(f"Operator tidak dikenal: {operator}")
    return OPERASI[operator](a, b)


def main():
    try:
        a = float(input("Angka pertama: "))
        operator = input("Operator (+ - * /): ").strip()
        b = float(input("Angka kedua: "))
        print("Hasil:", hitung(a, operator, b))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
