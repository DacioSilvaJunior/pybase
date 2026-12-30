"""Exemplos das principais operações e métodos de números inteiros (int)."""


def main():
    numero = int("42")
    binario = int("1010", 2)

    print("Converter texto para inteiro:", numero)
    print("Converter de binário:", binario)
    print("Soma:", numero + 8)
    print("Divisão inteira e resto:", divmod(numero, 5))
    print("Potência:", pow(2, 5))
    print("Valor absoluto:", abs(-numero))
    print("Quantidade de bits:", numero.bit_length())
    print("Quantidade de bits 1:", numero.bit_count())


if __name__ == "__main__":
    main()