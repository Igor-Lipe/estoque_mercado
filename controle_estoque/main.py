from estoque import (
    cadastrar_produto,
    entrada_estoque,
    saida_estoque
)
from relatorios import (
    mostrar_estoque,
    produtos_com_estoque_baixo,
    valor_total_estoque
)

def ler_inteiro(mensagem):
    while True:
        valor = input(mensagem)
        if valor.isdigit():
            return int(valor)
        else:
            print("Digite apenas números inteiros.")


def ler_float(mensagem):
    while True:
        valor = input(mensagem).replace(",", ".")
        try:
            return float(valor)
        except ValueError:
            print("Digite um valor numérico válido.")


def menu():
    print("\n=== CONTROLE DE ESTOQUE ===")
    print("1 - Cadastrar produto")
    print("2 - Entrada de estoque")
    print("3 - Saída de estoque")
    print("4 - Mostrar estoque")
    print("5 - Produtos com estoque baixo")
    print("6 - Valor total do estoque")
    print("0 - Sair")


while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        codigo = input("Código: ")
        nome = input("Nome: ")
        categoria = input("Categoria: ")
        quantidade = ler_inteiro("Quantidade: ")
        preco = ler_float("preco: ")
        cadastrar_produto(codigo, nome, categoria, quantidade, preco)

    elif opcao == "2":
        codigo = input("Código do produto: ")
        quantidade = ler_inteiro("Quantidade de entrada: ")
        entrada_estoque(codigo, quantidade)

    elif opcao == "3":
        codigo = input("Código do produto: ")
        quantidade = ler_inteiro("Quantidade de saída: ")
        saida_estoque(codigo, quantidade)

    elif opcao == "4":
        mostrar_estoque()

    elif opcao == "5":
        produtos_com_estoque_baixo()

    elif opcao == "6":
        valor_total_estoque()

    elif opcao == "0":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida.")
