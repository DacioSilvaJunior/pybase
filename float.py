"""Exemplos das principais operações e métodos de números decimais (float)."""


def main():
    numero = float("12.5")
    aproximado = 3.14159

    print("Converter texto para float:", numero)
    print("Soma:", numero + 0.5)
    print("Arredondar para duas casas:", round(aproximado, 2))
    print("Valor absoluto:", abs(-numero))
    print("É um número inteiro?:", numero.is_integer())
    print("Razão exata:", numero.as_integer_ratio())
    print("Representação hexadecimal:", numero.hex())
    print("Reconstruir de hexadecimal:", float.fromhex(numero.hex()))


if __name__ == "__main__":
    main()