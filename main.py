"""
Sistema de Gerenciamento de Estoque

Este sistema gerencia o estoque de produtos, permitindo visualizar itens,
registrar entradas e saídas de mercadorias.
"""

"""
Formato do dicionário 'estoque':
    Chave: nome do produto (str)
    Valor: dicionário contendo:
        - "quantidade" (int): número de unidades disponíveis.
        - "preco" (float): valor unitário do produto.
"""
estoque = {
    "notebook": {"quantidade": 10, "preco": 3500.00},
    "mouse": {"quantidade": 25, "preco": 80.50},
    "teclado": {"quantidade": 15, "preco": 150.00}
}

# Loop principal do sistema
while True:
    print("\n===================================")
    print("      SISTEMA DE ESTOQUE")
    print("===================================")
    print("1 - Visualizar Estoque Atual")
    print("2 - Registrar Entrada de Produto")
    print("3 - Registrar Saída de Produto")
    print("4 - Sair do Sistema")
    print("===================================")

    opcao = input("Digite a opção desejada: ")

    # Opção 1: Visualizar estoque
    if opcao == "1":
        for produto in estoque:
            print(produto, estoque[produto])

    # Opção 2: Entrada de produtos
    elif opcao == "2":
        produto = input("Digite o nome do produto: ").lower()
        quantidade = int(input("Digite a quantidade a adicionar: "))

        if produto in estoque:
            if quantidade > 0:
                estoque[produto]["quantidade"] += quantidade
                print("Entrada registrada com sucesso!")
            else:
                print("Quantidade inválida.")
        else:
            print("Produto não encontrado.")

    # Opção 3: Saída de produtos
    elif opcao == "3":
        produto = input("Digite o nome do produto: ").lower()
        quantidade_solicitada = int(input("Digite a quantidade a remover: "))

        if quantidade_solicitada > 0:
            if produto in estoque:
                if estoque[produto]["quantidade"] >= quantidade_solicitada:
                    estoque[produto]["quantidade"] -= quantidade_solicitada
                    print("Saída realizada com sucesso!")
                else:
                    print("Estoque insuficiente")
            else:
                print("Produto não encontrado")
        else:
            print("Quantidade inválida.")

    # Opção de encerramento
    elif opcao == "4":
        print("Encerrando o sistema... Até logo!")
        break

    # Fallback para opções inválidas
    else:
        print("Opção inválida. Tente novamente.")