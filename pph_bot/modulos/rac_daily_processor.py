import pandas as pd
from modulos.planilha_processor import PlanilhaProcessor
from datetime import datetime

class RacDailyProcessor(PlanilhaProcessor):
    def __init__(self, caminho_arquivo, daily_path, weekly_path, monthly_path):
        super().__init__(caminho_arquivo)
        self.daily_path = daily_path
        self.weekly_path = weekly_path
        self.monthly_path = monthly_path

    def atualizar_planilha(self):
        data_atual = datetime.today().strftime("%d-%m-%Y")
        self.df.at[118, 'E'] = data_atual  # Atualizar célula E119
        
        # Copiar dados das planilhas tratadas
        daily_df = pd.read_excel(self.daily_path, sheet_name='Sheet1')
        weekly_df = pd.read_excel(self.weekly_path, sheet_name='Sheet1')
        monthly_df = pd.read_excel(self.monthly_path, sheet_name='Sheet1')
        
        self.df.update(daily_df)
        self.df.update(weekly_df)
        self.df.update(monthly_df)
        self.salvar_planilha()
