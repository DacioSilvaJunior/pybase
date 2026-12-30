"""Exemplos de valores booleanos (bool) e conversões para verdadeiro/falso."""


def main():
    tem_acesso = True
    tarefa_concluida = False

    print("Acesso permitido:", tem_acesso)
    print("Negação:", not tarefa_concluida)
    print("E lógico:", tem_acesso and not tarefa_concluida)
    print("Ou lógico:", tem_acesso or tarefa_concluida)
    print("Converter número para bool:", bool(1), bool(0))
    print("Converter texto vazio para bool:", bool(""))
    print("Converter lista não vazia para bool:", bool(["Python"]))


if __name__ == "__main__":
    main()