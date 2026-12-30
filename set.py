"""Exemplos dos principais métodos de conjuntos (set)."""


def main():
    linguagens = {"Python", "SQL"}
    linguagens.add("R")
    linguagens.update(["Julia", "Java"])
    print("Adicionar itens:", linguagens)

    outras_linguagens = {"Python", "Scala", "Java"}
    print("União:", linguagens.union(outras_linguagens))
    print("Interseção:", linguagens.intersection(outras_linguagens))
    print("Diferença:", linguagens.difference(outras_linguagens))
    print("Diferença simétrica:", linguagens.symmetric_difference(outras_linguagens))
    print("É subconjunto?:", {"Python"}.issubset(linguagens))

    linguagens.discard("R")
    linguagens.remove("SQL")
    print("Depois de remover itens:", linguagens)


if __name__ == "__main__":
    main()