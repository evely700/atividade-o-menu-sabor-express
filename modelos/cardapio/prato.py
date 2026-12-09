from modelos.cardapio.item_cardapio import ItemCardapio

class Prato(ItemCardapio):
    def __init__(self, nome, preco, descricao):
        super().__init__(nome, preco)
        self.descricao = descricao

    def __str__(self):
        return (
            f"Prato: {self.nome} | "
            f"Preço: R$ {self.preco:.2f} | "
            f"Descrição: {self.descricao}"
        )
