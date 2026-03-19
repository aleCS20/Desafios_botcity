from modulos.planilha_processor import PlanilhaProcessor

class PPHDailyProcessor(PlanilhaProcessor):
    def processar(self):
        self.df = self.df[self.df['Model suffix'] != 'Adjust']  # Remover linhas com 'Adjust'
        self.df.drop(self.df.columns[1:-2], axis=1, inplace=True)  # Remover colunas especificadas
        self.salvar_planilha()
