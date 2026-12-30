"""Exemplos dos principais métodos de listas (list)."""


def main():
    linguagens = ["Python", "SQL"]

    linguagens.append("R")
    linguagens.extend(["Java", "Scala"])
    linguagens.insert(1, "Julia")
    print("Adicionar e inserir itens:", linguagens)
    print("Índice de SQL:", linguagens.index("SQL"))
    print("Quantidade de Python:", linguagens.count("Python"))

    removida = linguagens.pop()
    linguagens.remove("Julia")
    print("Item removido com pop:", removida)
    print("Depois das remoções:", linguagens)

    numeros = [3, 1, 2]
    numeros.sort()
    print("Lista ordenada:", numeros)
    numeros.reverse()
    print("Lista invertida:", numeros)
    print("Cópia da lista:", numeros.copy())
    numeros.clear()
    print("Lista após clear:", numeros)


if __name__ == "__main__":
    main()