"""Exemplos dos principais recursos de tuplas (tuple)."""


def main():
    cores = ("azul", "verde", "azul", "amarelo")

    print("Tupla:", cores)
    print("Acessar pelo índice:", cores[0])
    print("Fatiar a tupla:", cores[1:3])
    print("Quantidade de azul:", cores.count("azul"))
    print("Índice de verde:", cores.index("verde"))
    print("Tupla com um item:", ("Python",))
    primeira, segunda = cores[:2]
    print("Desempacotar:", primeira, segunda)


if __name__ == "__main__":
    main()