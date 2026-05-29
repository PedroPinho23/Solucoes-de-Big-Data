import pandas as pd
import numpy as np

print("--- Passo 1, 2 e 3: Leitura dos dados ---")
df_original = pd.read_csv('dados.csv', sep=';', engine='python')

print("\n--- Passo 4: Verificação inicial ---")
print("Informações gerais:")
df_original.info()
print("\nPrimeiras 5 linhas:")
print(df_original.head())
print("\nÚltimas 5 linhas:")
print(df_original.tail())

df_limpo = df_original.copy()

print("\n--- Passo 6: Substituir nulos em Calories por 0 ---")
df_limpo['Calories'] = df_limpo['Calories'].fillna(0)
print(df_limpo.to_string())

print("\n--- Passo 7: Substituir nulos em Date por '1900/01/01' ---")
df_limpo['Date'] = df_limpo['Date'].fillna("'1900/01/01'")
print(df_limpo.to_string())

print("\n--- Passo 8: Tentativa de transformar Date em datetime (e correção do erro) ---")
df_limpo['Date'] = df_limpo['Date'].replace("'1900/01/01'", np.nan)

df_limpo['Date'] = pd.to_datetime(df_limpo['Date'], errors='coerce')
print(df_limpo.to_string())

print("\n--- Passo 10: Tratar o valor 20201226 ---")
df_limpo['Date'] = df_limpo['Date'].replace("20201226", "2020/12/26")
df_limpo['Date'] = pd.to_datetime(df_limpo['Date'])
print(df_limpo.to_string())

print("\n--- Passo 11: Remover registros com Date nulo ---")
df_limpo.dropna(subset=['Date'], inplace=True)

print("\n--- Resultado Final ---")
print(df_limpo.to_string())
df_limpo.info()
