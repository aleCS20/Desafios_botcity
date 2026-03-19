import pandas as pd 
import openpyxl 

pathSpreadsheetWeekly = r'C:\Users\noturno\Downloads\PPHweekly.xlsx'
sheet_name = "Sheet1" 

# Carregar todas as abas do arquivo
wb = openpyxl.load_workbook(pathSpreadsheetWeekly)

# Carregar a planilha específica para um DataFrame
df_daily = pd.read_excel(pathSpreadsheetWeekly)

# Corrigir nomes das colunas removendo quebras de linha 
df_daily.columns = df_daily.columns.str.replace(r'\s+', ' ', regex=True).str.strip()
df_daily["Model.Suffix"] = df_daily["Model.Suffix"].str.strip()

# Remover linhas onde 'Model.Suffix' é 'ADJUST' ou 'DEFECT'
df_daily_tratada = df_daily[~df_daily['Model.Suffix'].isin(['ADJUST', 'DEFECT'])]

# Filtrar colunas que começam com "Over"
filter_columns_over = [col for col in df_daily_tratada.columns if col.startswith("Over")]

# Identificar intervalo de colunas a serem removidas
start = 'First Onhand'
end = df_daily_tratada.columns[df_daily_tratada.columns.str.startswith("Now")][0]

# Remover colunas de start a end (excluindo a última) e colunas "Over"
cols_to_remove = df_daily_tratada.loc[:, start:end].columns[:-1]  
df_daily_tratada = df_daily_tratada.drop(columns=cols_to_remove)
df_daily_tratada = df_daily_tratada.drop(columns=filter_columns_over)

# Salvar as alterações sem perder outras abas
with pd.ExcelWriter(pathSpreadsheetWeekly, engine='openpyxl', mode='w') as writer:
    for sheet in wb.sheetnames:
        if sheet == sheet_name:
            df_daily_tratada.to_excel(writer, sheet_name=sheet, index=False)
        else:
            temp_df = pd.read_excel(pathSpreadsheetWeekly, sheet_name=sheet)
            temp_df.to_excel(writer, sheet_name=sheet, index=False)