import pandas as pd
from datetime import datetime, timedelta
import re
import openpyxl


caminho_arquivo = r'C:\Users\Usuário\Desktop\Projetos\planilhas\datasets\PPHdaily.xlsx'
sheet_name = "Sheet1"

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


def processar_cabecalho_planilha(df):
    # Lê a planilha e converte os cabeçalhos de datas no formato YYYY-MM-DD
    # df = pd.read_excel(caminho_arquivo)

    # if isinstance(df, dict):
    #     raise ValueError("Mais de uma aba foi detectada! Defina o nome correto da aba.")

    padrao = re.compile(r"(D-\d+|Now)\s+(\d{2}-[A-Za-z]{3})")
    datas_cabecalho = {}
    now_data = None
    novos_cabecalhos = []

    for col in df.columns:
        match = padrao.search(str(col))
        if match:
            chave, data_str = match.groups()
            data_formatada = datetime.strptime(data_str, "%d-%b").replace(year=datetime.today().year)
            datas_cabecalho[chave] = data_formatada.strftime('%Y-%m-%d')
            if chave == "Now":
                now_data = data_formatada
            novos_cabecalhos.append(data_formatada.strftime('%Y-%m-%d'))
        else:
            novos_cabecalhos.append(col)

    if not now_data:
        raise ValueError("Não foi possível encontrar a data  'Now'.")
    df.columns = novos_cabecalhos
    
    return df

def remover_colunas_indesejadas(df):
      
    # Encontrar a posição de 'First Onhand'
    if 'First Onhand' in df.columns:
        start_index = df.columns.get_loc('First Onhand')
    else:
        start_index = None
    
    data_hoje = datetime.today()
    primeiro_dia_mes_corrente = data_hoje.replace(day=1)
    primeiro_dia_mes_anterior = (primeiro_dia_mes_corrente - timedelta(days=1)).replace(day=1)
    
    # Encontrar a posição da primeira data do mês anterior
    primeiro_dia_str = primeiro_dia_mes_anterior.strftime('%Y-%m-%d')
    if primeiro_dia_str in df.columns:
        end_index = df.columns.get_loc(primeiro_dia_str)
        print(f'end: {primeiro_dia_str}')
    else:
        end_index = None

    if start_index is not None and end_index is not None:
        cols_to_remove = df.columns[start_index:end_index ]
        df = df.drop(columns=cols_to_remove)

    # Remover colunas que começam com "Over"
    filter_columns_over = [col for col in df.columns if col.startswith("Over")]
    df = df.drop(columns=filter_columns_over, errors='ignore')
    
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
    df_processado, wb = carregar_planilha(caminho_arquivo, sheet_name)
    df_processado = processar_cabecalho_planilha(df_processado)
    df_processado = limpar_colunas(df_processado)
    df_processado = remover_colunas_indesejadas(df_processado)
    df_processado = remover_modelos(df_processado, ['ADJUST', 'DEFECT'])
    salvar_planilha(df_processado, wb, caminho_arquivo, sheet_name)
    print(f"Processamento concluído e salvo em: {caminho_arquivo}")
    
processar_arquivo()