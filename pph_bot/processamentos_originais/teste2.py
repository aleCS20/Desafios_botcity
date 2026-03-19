import pandas as pd
import openpyxl

def carregar_planilha(path, sheet_name):
    """Carrega a planilha e retorna um DataFrame junto com o objeto Workbook."""
    wb = openpyxl.load_workbook(path)
    df = pd.read_excel(path, sheet_name=sheet_name)
    return df, wb

def limpar_colunas(df):
    """Corrige nomes das colunas removendo quebras de linha e espaços extras."""
    df.columns = df.columns.str.replace(r'\s+', ' ', regex=True).str.strip()
    df['Model.Suffix'] = df['Model.Suffix'].str.strip()
    return df

def remover_modelos(df, modelos_remover):
    """Remove linhas onde 'Model.Suffix' está na lista de modelos a remover."""
    return df[~df['Model.Suffix'].isin(modelos_remover)]

def remover_colunas_indesejadas(df):
    """Remove colunas entre 'First Onhand' e a coluna antes de 'Now', além das colunas que começam com 'Over'."""
    filter_columns_over = [col for col in df.columns if col.startswith("Over")]
    start = 'First Onhand'
    end = df.columns[df.columns.str.startswith("Now")][0]

    # Remover colunas de start a end (excluindo a última) e colunas "Over"
    cols_to_remove = df.loc[:, start:end].columns[:-1]  
    df = df.drop(columns=cols_to_remove)
    df = df.drop(columns=filter_columns_over)
    
    return df

def salvar_planilha(df, wb, path, sheet_name):
    """Salva o DataFrame tratado na planilha sem perder outras abas."""
    with pd.ExcelWriter(path, engine='openpyxl', mode='w') as writer:
        for sheet in wb.sheetnames:
            if sheet == sheet_name:
                df.to_excel(writer, sheet_name=sheet, index=False)
            else:
                temp_df = pd.read_excel(path, sheet_name=sheet)
                temp_df.to_excel(writer, sheet_name=sheet, index=False)

def processar_arquivo():
    """Função principal sem parâmetros que executa o processamento completo."""
    pathSpreadsheetWeekly = r'C:\Users\noturno\Downloads\PPHweekly.xlsx'
    sheet_name = "Sheet1"
    df, wb = carregar_planilha(pathSpreadsheetWeekly, sheet_name)
    df = limpar_colunas(df)
    df = remover_modelos(df, ['ADJUST', 'DEFECT'])
    df = remover_colunas_indesejadas(df)
    salvar_planilha(df, wb, pathSpreadsheetWeekly, sheet_name)
    print(f"Processamento concluído e salvo em: {pathSpreadsheetWeekly}")

# **Executando o processamento da planilha**
processar_arquivo()
