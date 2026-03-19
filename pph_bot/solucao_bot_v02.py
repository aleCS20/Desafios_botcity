import os
from botcity.core import DesktopBot
from botcity.web import WebBot, Browser
from modulos.pph_daily_processor import PPHDailyProcessor
from modulos.pph_monthly_processor import PPHMonthlyProcessor
from modulos.pph_weekly_processor import PPHWeeklyProcessor
from modulos.rac_daily_processor import RacDailyProcessor

class AutomacaoPSI:
    def __init__(self, caminho_planilhas):
        self.desktop_bot = DesktopBot()
        self.web_bot = WebBot()
        self.web_bot.browser = Browser.CHROME
        
        self.daily = PPHDailyProcessor(os.path.join(caminho_planilhas, "PPHdaily.xlsx"))
        self.weekly = PPHWeeklyProcessor(os.path.join(caminho_planilhas, "PPHweekly.xlsx"))
        self.monthly = PPHMonthlyProcessor(os.path.join(caminho_planilhas, "PPHMonthly.xlsx"))
        self.rac = RacDailyProcessor(
            os.path.join(caminho_planilhas, "RAC_Daily Kit PSI by Model_20250212.xlsx"),
            os.path.join(caminho_planilhas, "PPHdaily.xlsx"),
            os.path.join(caminho_planilhas, "PPHweekly.xlsx"),
            os.path.join(caminho_planilhas, "PPHMonthly.xlsx")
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
    caminho_planilhas = "C:/Users/Alessandro/Documents/Programacao/LG/desafios/pph_bot/planilhas"
    automacao = AutomacaoPSI(caminho_planilhas)
    automacao.executar()
