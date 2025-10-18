import pandas as pd  # type: ignore
import requests  # type: ignore
import time

arquivo = "relacao-fornecedoras-PAT-ate 31-03.xlsx"

df = pd.read_excel(arquivo)

df['Bairro'] = ''

def consultar_bairro_por_cnpj(cnpj):
    cnpj = str(cnpj).zfill(14).replace('.', '').replace('/', '').replace('-', '')
    url = f"https://brasilapi.com.br/api/cnpj/v1/{cnpj}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            bairro = data.get('bairro', '')
            return bairro
        else:
            return "CNPJ inválido ou não encontrado"
    except:
        return "Erro na consulta"

for i, row in df.iterrows():
    cnpj = row['CNPJ']
    if pd.isna(cnpj):
        continue
    bairro = consultar_bairro_por_cnpj(cnpj)
    df.at[i, 'Bairro'] = bairro
    print(f"{i+1}/{len(df)} - CNPJ: {cnpj} - Bairro: {bairro}")
    time.sleep(1)  

df.to_excel("resultado-bairros-cnpjs.xlsx", index=False)
print("Consulta finalizada! Arquivo salvo como 'resultado-bairros-cnpjs.xlsx'")