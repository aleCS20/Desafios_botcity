from modulos.planilha_processor import PlanilhaProcessor

class PPHMonthlyProcessor(PlanilhaProcessor):
    def processar(self):
        self.df.drop(self.df.columns[1:-2], axis=1, inplace=True)
        self.salvar_planilha()