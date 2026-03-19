from openpyxl import load_workbook, Workbook
import os

pla_pph_daily = r"C:\LG\Desafios\pph_bot\planilhas\PPHdaily1.xlsx"
pla_pph_weekly = r"C:\LG\Desafios\pph_bot\planilhas\PPHweekly1.xlsx"
pla_pph_monthly = r"C:\LG\Desafios\pph_bot\planilhas\PPHMonthly1.xlsx"
pla_daily_psi = r"C:\LG\Desafios\pph_bot\planilhas\RAC_Daily Kit PSI by Model_20250212.xlsx"

# abas de origem das planilhas
plan_daily = load_workbook(pla_pph_daily)
aba_planilha1 = plan_daily["Sheet1"]

plan_weekly = load_workbook(pla_pph_weekly)
aba_planilha3 = plan_weekly["Sheet1"]

plan_monthly = load_workbook(pla_pph_monthly)
aba_planilha5 = plan_monthly["Sheet1"]
## ===================================================================================== 

# aba de destino planilha Rac daily kit psi -> aba PPH Daily data
plan_daily_psi = load_workbook(pla_daily_psi)
aba_planilha2 = plan_daily_psi["PPH DAILY 02_12"]

# aba de destino planilha Rac daily kit psi -> aba PPH weekly data
plan_daily_psi = load_workbook(pla_daily_psi)
aba_planilha4 = plan_daily_psi["PPH WEEKLY 02_12"]

# aba de destino planilha Rac daily kit psi -> aba PPH Monthly data
plan_daily_psi = load_workbook(pla_daily_psi)
aba_planilha6 = plan_daily_psi["PPH MONTHLY 02_12"]
## ====================================================================================

linha_i_origem = 2
linha_i_destino = 3
#realizando a iteração com as planilhas de origem e destino
for i, linha in enumerate(aba_planilha1.iter_rows(min_row=linha_i_origem, 
                                               max_row=aba_planilha1.max_row, 
                                               min_col=1, max_col=aba_planilha1.max_column)):
        for j, celula in enumerate(linha):
            nova_linha = linha_i_destino + i 
            nova_coluna = celula.column

            aba_planilha2.cell(row=nova_linha, column=nova_coluna, value=celula.value)

linha_j_origem = 2
linha_j_destino = 3

#realizando a iteração com as planilhas de origem e destino
for i, linha in enumerate(aba_planilha3.iter_rows(min_row=linha_j_origem, 
                                               max_row=aba_planilha3.max_row, 
                                               min_col=1, max_col=aba_planilha3.max_column)):
        for j, celula in enumerate(linha):
            nova_linha = linha_j_destino + i 
            nova_coluna = celula.column

            aba_planilha4.cell(row=nova_linha, column=nova_coluna, value=celula.value)

linha_k_origem = 2
linha_k_destino = 3

#realizando a iteração com as planilhas de origem e destino
for i, linha in enumerate(aba_planilha5.iter_rows(min_row=linha_k_origem, 
                                               max_row=aba_planilha5.max_row, 
                                               min_col=1, max_col=aba_planilha5.max_column)):
        for j, celula in enumerate(linha):
            nova_linha = linha_k_destino + i 
            nova_coluna = celula.column

            aba_planilha6.cell(row=nova_linha, column=nova_coluna, value=celula.value)


## ===========================================================================
#salvando as informações ajustadas na planilha RAC_Daily kit PSI ...
plan_daily_psi.save(pla_daily_psi)

plan_daily.close()
plan_daily_psi.close()

print("Os dados foram copiados para o destinho corretamente!")

