# https://github.com/Marcelosantos-c/loja.py.git

from abc import ABC, abstractmethod

# Classe Abstrata
class Produto(ABC):
    def __init__(self, nome: str, preco_base: float):
        self.nome = nome
        self.preco_base = preco_base

    @abstractmethod
    def calcular_preco_final(self) -> float:
        """Método abstrato que deve ser implementado pelas subclasses"""
        pass


# Classe Produto Físico
class ProdutoFisico(Produto):
    def __init__(self, nome: str, preco_base: float, custo_frete: float):
        super().__init__(nome, preco_base)
        self.custo_frete = custo_frete

    def calcular_preco_final(self) -> float:
        return self.preco_base + self.custo_frete


# Classe Produto Digital
class ProdutoDigital(Produto):
    def __init__(self, nome: str, preco_base: float, taxa_servico: float):
        super().__init__(nome, preco_base)
        self.taxa_servico = taxa_servico

    def calcular_preco_final(self) -> float:
        return self.preco_base + self.taxa_servico


# Simulação de carrinho de compras
if __name__ == "__main__":
    carrinho = [
        ProdutoFisico("celular", 3000.0, 150.0),
        ProdutoDigital("Curso Python", 200.0, 20.0),
        ProdutoFisico("Fone de Ouvido", 150.0, 25.0),
        ProdutoDigital("E-book POO", 50.0, 5.0)
    ]

    total_compra = 0
    print("Carrinho de Compras:\n")

    for produto in carrinho:
        preco_final = produto.calcular_preco_final()
        print(f"{produto.nome}: R$ {preco_final:.2f}")
        total_compra += preco_final

    print("\nValor total da compra: R$ {:.2f}".format(total_compra))