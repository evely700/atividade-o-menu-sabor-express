from modelos.cardapio.item_cardapio import ItemCardapio
from modelos.avaliacao  import Avaliacao

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self.nome = nome.strip().title()
        self.categoria = categoria.strip().upper()
        self.ativo = False
        self.cardapio = []
        self.avaliacoes = []
        # Mantém o nome antigo do atributo para compatibilidade com o projeto original.
        self.avaliacao = self.avaliacoes
        Restaurante.restaurantes.append(self)

    def alternar_estado(self):
        self.ativo = not self.ativo

    def __str__(self):
        return f"{self.nome} | {self.categoria}"

    @classmethod
    def buscar_por_nome(cls, nome):
        nome_busca = nome.strip().casefold()
        for restaurante in cls.restaurantes:
            if restaurante.nome.strip().casefold() == nome_busca:
                return restaurante
        return None

    @classmethod
    def listar_restaurantes(cls):
        cabecalho = (
            f"{'Nome do restaurante'.ljust(22)} | "
            f"{'Categoria'.ljust(20)} | "
            f"{'Avaliação'.ljust(10)} | Status"
        )
        print(cabecalho)
        for restaurante in cls.restaurantes:
            status = "ativado" if restaurante.ativo else "desativado"
            print(
                f"{restaurante.nome.ljust(22)} | "
                f"{restaurante.categoria.ljust(20)} | "
                f"{restaurante.media_avaliacao:.1f}".ljust(58)
                + f" | {status}"
            )

    def receber_avaliacao(self, cliente, nota):
        if not isinstance(nota, int) or isinstance(nota, bool) or not 1 <= nota <= 5:
            return False
        self.avaliacoes.append(Avaliacao(cliente, nota))
        return True

    @property
    def media_avaliacao(self):
        if not self.avaliacoes:
            return 0.0
        soma = sum(avaliacao.nota for avaliacao in self.avaliacoes)
        return round(soma / len(self.avaliacoes), 1)

    def adicionar_no_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self.cardapio.append(item)
            return True
        return False

    def exibir_cardapio(self):
        print(f"\nCardápio do restaurante {self.nome}\n")
        if not self.cardapio:
            print("O cardápio está vazio.")
            return

        for indice, item in enumerate(self.cardapio, start=1):
            print(f"{indice}. {item}")
