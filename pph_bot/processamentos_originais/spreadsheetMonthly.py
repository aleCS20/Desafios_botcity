import pandas as pd
import openpyxl

# Caminho do arquivo Excel
pathSpreadsheetMonthly = r'C:\Users\noturno\Downloads\PPHMonthly.xlsx'
sheet_name = "Sheet1"  # Substitua pelo nome correto da aba

# Carregar todas as abas do arquivo
wb = openpyxl.load_workbook(pathSpreadsheetMonthly)

# Carregar a planilha específica para um DataFrame
df_Monthly = pd.read_excel(pathSpreadsheetMonthly, sheet_name=sheet_name)

# Corrigir nomes das colunas removendo quebras de linha
df_Monthly.columns = df_Monthly.columns.str.replace(r'\s+', ' ', regex=True).str.strip()
df_Monthly['Model.Suffix'] = df_Monthly['Model.Suffix'].str.strip()

# Remover linhas onde 'Model.Suffix' é 'ADJUST' ou 'DEFECT'
df_Monthly_tratada = df_Monthly[~df_Monthly['Model.Suffix'].isin(['ADJUST', 'DEFECT'])]

# Identificar colunas que começam com "Over"
filter_columns_over = [col for col in df_Monthly_tratada.columns if col.startswith("Over")]

# Encontrar índice da primeira coluna que começa com "Now"
end_index = df_Monthly_tratada.columns.get_loc(df_Monthly_tratada.columns[df_Monthly_tratada.columns.str.startswith("Now")][0])

# Identificar a coluna imediatamente antes de "Now"
col_before_now = df_Monthly_tratada.columns[end_index - 1] if end_index > 0 else None

# Remover colunas entre 'First Onhand' e a coluna antes da que vem imediatamente antes de "Now"
if col_before_now:
    cols_to_remove = df_Monthly_tratada.loc[:, 'First Onhand':df_Monthly_tratada.columns[end_index - 2]].columns
    df_Monthly_tratada = df_Monthly_tratada.drop(columns=cols_to_remove)

# Remover colunas que começam com "Over"
df_Monthly_tratada = df_Monthly_tratada.drop(columns=filter_columns_over)

# Salvar as alterações sem perder outras abas
with pd.ExcelWriter(pathSpreadsheetMonthly, engine='openpyxl', mode='w') as writer:
    for sheet in wb.sheetnames:
        if sheet == sheet_name:
            df_Monthly_tratada.to_excel(writer, sheet_name=sheet, index=False)
        else:
            temp_df = pd.read_excel(pathSpreadsheetMonthly, sheet_name=sheet)
            temp_df.to_excel(writer, sheet_name=sheet, index=False)
