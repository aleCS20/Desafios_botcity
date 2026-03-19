import pandas as pd

class PlanilhaProcessor:
    """Classe base para processadores de planilhas."""
    def __init__(self, caminho_arquivo):
        self.caminho_arquivo = caminho_arquivo
        self.df = pd.read_excel(caminho_arquivo, sheet_name='Sheet1')
        #exibir abas disponíveis
        with pd.ExcelFile(caminho_arquivo) as xls:
            print("Abas disponíveis:", xls.sheet_names)

    def salvar_planilha(self):
        self.df.to_excel(self.caminho_arquivo, index=False)

