"""Exemplos das principais operações e métodos de strings (str)."""


def main():
    texto = "  Python para análise de dados  "

    print("Texto sem espaços extras:", texto.strip())
    print("Maiúsculas:", texto.upper())
    print("Minúsculas:", texto.lower())
    print("Substituição:", texto.replace("dados", "Python"))
    print("Palavras:", texto.split())
    print("Juntar palavras:", "-".join(["Python", "é", "legal"]))
    print("Começa com Python:", texto.strip().startswith("Python"))
    print("Posição de 'análise':", texto.find("análise"))
    print("Quantidade de letras 'a':", texto.count("a"))
    print("String formatada:", "Olá, {}!".format("mundo"))
    print("Contém somente dígitos:", "2026".isdigit())


if __name__ == "__main__":
    main()