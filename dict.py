"""Exemplos dos principais métodos de dicionários (dict)."""


def main():
    pessoa = {"nome": "Ana", "idade": 30}

    pessoa["cidade"] = "São Paulo"
    pessoa.update({"idade": 31})
    print("Acessar valor:", pessoa["nome"])
    print("Acessar com get:", pessoa.get("profissao", "não informada"))
    print("Chaves:", list(pessoa.keys()))
    print("Valores:", list(pessoa.values()))
    print("Pares de chave e valor:", list(pessoa.items()))
    print("Definir valor padrão:", pessoa.setdefault("ativo", True))

    removida = pessoa.pop("cidade")
    print("Valor removido:", removida)
    print("Remover e obter último par:", pessoa.popitem())
    print("Criar dicionário com fromkeys:", dict.fromkeys(["a", "b"], 0))
    print("Cópia:", pessoa.copy())
    pessoa.clear()
    print("Dicionário após clear:", pessoa)


if __name__ == "__main__":
    main()