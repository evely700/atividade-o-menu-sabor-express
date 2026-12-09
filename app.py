import os
from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def exibir_nome_do_programa():
    print("""
╭━━━┳━━━┳━╮╱╭┳━━━┳━━━╮
┃╭━╮┃╭━━┫┃╰╮┃┃╭━╮┃╭━╮┃
┃╰━━┫╰━━┫╭╮╰╯┃┃╱┃┃┃╱╰╯
╰━━╮┃╭━━┫┃╰╮┃┃╰━╯┃┃╱╭╮
┃╰━╯┃╰━━┫┃╱┃┃┃╭━╮┃╰━╯┃
╰━━━┻━━━┻╯╱╰━┻╯╱╰┻━━━╯
""")


def exibir_opcoes():
    print("1. Cadastrar restaurante")
    print("2. Listar restaurantes")
    print("3. Alternar estado do restaurante")
    print("4. Adicionar avaliação")
    print("5. Adicionar item ao cardápio")
    print("6. Exibir cardápio")
    print("7. Sair\n")


def exibir_subtitulo(texto):
    print("\n" + "*" * len(texto))
    print(texto)
    print("*" * len(texto) + "\n")


def pausar():
    input("\nPressione Enter para voltar ao menu...")


def cadastrar_novo_restaurante():
    exibir_subtitulo("Cadastro de novos restaurantes")
    nome = input("Digite o nome do restaurante: ").strip()
    categoria = input("Digite a categoria do restaurante: ").strip()

    if not nome or not categoria:
        print("Nome e categoria não podem ficar vazios.")
        return

    Restaurante(nome, categoria)
    print(f"O restaurante {nome.title()} foi cadastrado com sucesso!")


def listar_restaurantes():
    exibir_subtitulo("Listando restaurantes")
    if not Restaurante.restaurantes:
        print("Nenhum restaurante cadastrado.")
    else:
        Restaurante.listar_restaurantes()


def alternar_estado_restaurante():
    exibir_subtitulo("Alternar estado do restaurante")
    nome = input("Digite o nome do restaurante: ")
    restaurante = Restaurante.buscar_por_nome(nome)

    if restaurante:
        restaurante.alternar_estado()
        status = "ativado" if restaurante.ativo else "desativado"
        print(f"O restaurante {restaurante.nome} foi {status} com sucesso!")
    else:
        print("O restaurante não foi encontrado.")


def adicionar_avaliacao():
    exibir_subtitulo("Adicionar avaliação")
    nome = input("Digite o nome do restaurante: ")
    restaurante = Restaurante.buscar_por_nome(nome)

    if not restaurante:
        print("O restaurante não foi encontrado.")
        return

    cliente = input("Digite o nome do cliente: ").strip()
    try:
        nota = int(input("Digite a nota (1 a 5): "))
    except ValueError:
        print("Nota inválida. Digite um número inteiro de 1 a 5.")
        return

    if restaurante.receber_avaliacao(cliente, nota):
        print("Avaliação registrada com sucesso!")
    else:
        print("Nota inválida. A avaliação deve ser um número inteiro de 1 a 5.")


def adicionar_item_cardapio():
    exibir_subtitulo("Adicionar item ao cardápio")
    nome = input("Digite o nome do restaurante: ")
    restaurante = Restaurante.buscar_por_nome(nome)

    if not restaurante:
        print("O restaurante não foi encontrado.")
        return

    print("1. Prato")
    print("2. Bebida")
    try:
        tipo = int(input("Escolha o tipo (1 ou 2): "))
    except ValueError:
        print("Opção inválida.")
        return

    if tipo not in (1, 2):
        print("Opção inválida.")
        return

    nome_item = input("Nome do item: ").strip()
    if not nome_item:
        print("O nome do item não pode ficar vazio.")
        return

    try:
        preco = float(input("Preço (R$): ").strip().replace(",", "."))
        if preco < 0:
            raise ValueError
    except ValueError:
        print("Preço inválido. Digite um valor numérico positivo.")
        return

    if tipo == 1:
        descricao = input("Descrição do prato: ").strip()
        item = Prato(nome_item, preco, descricao)
    else:
        tamanho = input("Tamanho (ex: 300ml, 1L): ").strip()
        item = Bebida(nome_item, preco, tamanho)

    restaurante.adicionar_no_cardapio(item)
    print(f"{nome_item} foi adicionado ao cardápio de {restaurante.nome}!")


def exibir_cardapio_restaurante():
    exibir_subtitulo("Exibir cardápio")
    nome = input("Digite o nome do restaurante: ")
    restaurante = Restaurante.buscar_por_nome(nome)

    if restaurante:
        restaurante.exibir_cardapio()
    else:
        print("O restaurante não foi encontrado.")


def escolher_opcao():
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção inválida! Digite um número de 1 a 7.")
        return True

    if opcao == 1:
        cadastrar_novo_restaurante()
    elif opcao == 2:
        listar_restaurantes()
    elif opcao == 3:
        alternar_estado_restaurante()
    elif opcao == 4:
        adicionar_avaliacao()
    elif opcao == 5:
        adicionar_item_cardapio()
    elif opcao == 6:
        exibir_cardapio_restaurante()
    elif opcao == 7:
        print("Até logo!")
        return False
    else:
        print("Opção inválida! Escolha uma opção de 1 a 7.")
    return True


def main():
    executando = True
    while executando:
        limpar_tela()
        exibir_nome_do_programa()
        exibir_opcoes()
        executando = escolher_opcao()
        if executando:
            pausar()


if __name__ == "__main__":
    main()
