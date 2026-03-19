import pandas as pd
from datetime import datetime
from botcity.core import DesktopBot
from botcity.web import WebBot, Browser
import os

class PlanilhaProcessor:
    """Classe base para processadores de planilhas."""
    def __init__(self, caminho_arquivo):
        self.caminho_arquivo = caminho_arquivo
        self.df = pd.read_excel(caminho_arquivo, sheet_name='Sheet1')

    def salvar_planilha(self):
        self.df.to_excel(self.caminho_arquivo, index=False)

class PPHDailyProcessor(PlanilhaProcessor):
    def processar(self):
        self.df = self.df[self.df['Model suffix'] != 'Adjust']  # Remover linhas com 'Adjust'
        self.df.drop(self.df.columns[1:-2], axis=1, inplace=True)  # Remover colunas especificadas
        self.salvar_planilha()

class PPHWeeklyProcessor(PlanilhaProcessor):
    def processar(self):
        self.df = self.df[self.df['Model suffix'] != 'Adjust']
        self.df.drop(self.df.columns[1:-2], axis=1, inplace=True)
        self.salvar_planilha()

class PPHMonthlyProcessor(PlanilhaProcessor):
    def processar(self):
        self.df.drop(self.df.columns[1:-2], axis=1, inplace=True)
        self.salvar_planilha()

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

class AutomacaoPSI:
    def __init__(self, caminho_planilhas):
        self.desktop_bot = DesktopBot()
        self.web_bot = WebBot()
        self.web_bot.browser = Browser.CHROME
        
        self.daily = PPHDailyProcessor(os.path.join(caminho_planilhas, "pph_daily.xlsx"))
        self.weekly = PPHWeeklyProcessor(os.path.join(caminho_planilhas, "pph_weekly.xlsx"))
        self.monthly = PPHMonthlyProcessor(os.path.join(caminho_planilhas, "pph_monthly.xlsx"))
        self.rac = RacDailyProcessor(
            os.path.join(caminho_planilhas, "Rac_Daily_PSI.xlsx"),
            os.path.join(caminho_planilhas, "pph_daily.xlsx"),
            os.path.join(caminho_planilhas, "pph_weekly.xlsx"),
            os.path.join(caminho_planilhas, "pph_monthly.xlsx")
        )

    def executar(self):
        self.desktop_bot.logger.info("Iniciando automação...")
        self.daily.processar()
        self.weekly.processar()
        self.monthly.processar()
        self.rac.atualizar_planilha()
        self.desktop_bot.logger.info("Automação concluída com sucesso!")
        self.desktop_bot.alert("Processo concluído!", "Automação Finalizada")

if __name__ == "__main__":
    caminho_planilhas = "C:\\LG\\Desafios\\pph_report_bot\\planilhas"
    automacao = AutomacaoPSI(caminho_planilhas)
    automacao.executar()
