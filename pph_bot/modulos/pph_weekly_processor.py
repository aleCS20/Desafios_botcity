from modulos.planilha_processor import PlanilhaProcessor

class PPHWeeklyProcessor(PlanilhaProcessor):
    def processar(self):
        self.df = self.df[self.df['Model suffix'] != 'Adjust']
        self.df.drop(self.df.columns[1:-2], axis=1, inplace=True)
        self.salvar_planilha()