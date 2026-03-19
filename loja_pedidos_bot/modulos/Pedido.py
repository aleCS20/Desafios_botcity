from functools import reduce

class Pedido:
    def __init__(self, produtos: list, quantidade: dict, cliente: str, status: str = "Novo"):
        self.produtos = produtos
        self.quantidade = quantidade
        self.cliente = cliente
        self.status = status

    def total_pedido(self) -> float:
        return reduce(lambda total, produto: total + produto.preco * self.quantidade[produto], self.produtos, 0)

    def detalhes_pedido(self) -> str:
        detalhes = [f"Cliente: {self.cliente}, Status: {self.status}"]
        for produto in self.produtos:
            detalhes.append(f"{produto.detalhes()} - Quantidade: {self.quantidade[produto]}")
        return "\n".join(detalhes)

