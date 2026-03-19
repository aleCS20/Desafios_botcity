import json
import pickle
import functools
from modulos.Pedido import Pedido
from functools import reduce

def log_atividade(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] Método: {func.__name__}, Args: {args}, Retorno: {result}")
        return result
    return wrapper

class GestorDePedidos:
    def __init__(self):
        self.pedidos = []

    @log_atividade
    def adicionar_pedido(self, pedido: Pedido):
        self.pedidos.append(pedido)

    @log_atividade
    def listar_pedidos_por_status(self, status: str):
        return list(filter(lambda p: p.status == status, self.pedidos))

    def pedidos_por_categoria(self, categoria: str):
        return sum(1 for pedido in self.pedidos for produto in pedido.produtos if produto.categoria == categoria)

    def total_vendas(self) -> float:
        return reduce(lambda total, pedido: total + pedido.total_pedido(), self.pedidos, 0)

    def salvar_dados_json(self, caminho: str):
        try:
            with open(caminho, 'w') as f:
                json.dump([pedido.__dict__ for pedido in self.pedidos], f)
        except FileNotFoundError:
            print("Erro ao salvar dados em JSON.")

    def carregar_dados_json(self, caminho: str):
        try:
            with open(caminho, 'r') as f:
                self.pedidos = json.load(f)
        except FileNotFoundError:
            print("Arquivo JSON não encontrado.")

    def salvar_dados_binario(self, caminho: str):
        try:
            with open(caminho, 'wb') as f:
                pickle.dump(self.pedidos, f)
        except FileNotFoundError:
            print("Erro ao salvar dados em binário.")

    def carregar_dados_binario(self, caminho: str):
        try:
            with open(caminho, 'rb') as f:
                self.pedidos = pickle.load(f)
        except FileNotFoundError:
            print("Arquivo binário não encontrado.")
