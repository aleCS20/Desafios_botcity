# EQUIPE TURING - INTEGRANTES 
# --> Alessandro Barbosa de Oliveira
# --> Alexsander René Ferreira de Oliveira
# --> Ana Karoline Vieria de Souza
# --> Luciana Ramos Damasceno Maciel 

# Import for the Web Bot
from botcity.web import WebBot, Browser, By

# Import for integration with BotCity Maestro SDK
from botcity.maestro import *
import pandas as pd
from webdriver_manager.chrome import ChromeDriverManager
from modulos.Pedido import Pedido
from modulos.Produto import Produto
from modulos.GestorPedidos import GestorDePedidos

# Disable errors if we are not connected to Maestro
BotMaestroSDK.RAISE_NOT_CONNECTED = False


class Bot(WebBot):

    def configurar_bot(self):
        self.headless = False
        self.browser = Browser.CHROME
        self.driver_path = ChromeDriverManager().install()

    def carregar_planilha(self, caminho='resources/Planilha_dados.xlsx'):
        try:
            dados = pd.read_excel(caminho)
            print("\nDados da planilha carregados:")
            print(dados)

            for _, linha in dados.iterrows():
                cliente = linha["Cliente"]
                
                produtos = []
                quantidade = {}
                             
                for i in range(1, 4):
                    nome_produto = linha[f"Produto_{i}"]
                    preco_produto = linha[f"Preco_{i}"]
                    categoria_produto = linha[f"Categoria_{i}"]
                    qtd_produto = linha[f"Quantidade_{i}"]

                    if nome_produto and preco_produto > 0 and qtd_produto > 0:
                        produto = Produto(nome=nome_produto, preco=preco_produto, categoria=categoria_produto)
                        produtos.append(produto)
                        quantidade[produto] = qtd_produto
                
                pedido = Pedido(produtos=produtos, quantidade=quantidade, cliente=cliente)
                self.gestor.adicionar_pedido(pedido)

        except FileNotFoundError:
            print("Arquivo de planilha não encontrado.")

        except Exception as e:
            print(f"Ocorreu um erro ao carregar a planilha: {e}")


    def action(self, execution=None):
        maestro = BotMaestroSDK.from_sys_args()
        execution = maestro.get_execution()
        
        print(f"Task ID is: {execution.task_id}")
        print(f"Task Parameters are: {execution.parameters}")

        try:
            self.configurar_bot()
            gestor = GestorDePedidos()
            self.carregar_planilha()


        except Exception as ex:
            print(f"Erro: {ex}")
            self.save_screenshot('erro.png')
        
        finally:
            self.wait(3000)
            self.stop_browser()

        # Uncomment to mark this task as finished on BotMaestro
        # maestro.finish_task(
        #     task_id=execution.task_id,
        #     status=AutomationTaskFinishStatus.SUCCESS,
        #     message="Task Finished OK."
        # )


    def not_found(label):
        print(f"Element not found: {label}")

if __name__ == '__main__':
    Bot.main()
