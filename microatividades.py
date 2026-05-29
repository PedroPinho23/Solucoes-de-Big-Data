import pandas as pd

print("--- Microatividade 1 ---")
df = pd.read_csv('dados.csv', sep=';', engine='python')
print(df)
print("\n")

print("--- Microatividade 2 ---")
df_subset = df[['Duration', 'Pulse', 'Calories']]
print(df_subset)
print("\n")

print("--- Microatividade 3 ---")
pd.options.display.max_rows = 9999
print(df.to_string())
print("\n")

print("--- Microatividade 4 ---")
print("Primeiras 10 linhas:")
print(df.head(10))
print("\nÚltimas 10 linhas:")
print(df.tail(10))
print("\n")

print("--- Microatividade 5 ---")
print(df.info())

print("O total de linhas: 32")
print("O total de colunas: 6")
print("A quantidade de dados nulos: Calories (2 nulos), Date (1 nulo)")
print("O tipo de dado de cada coluna: ID(int64), Duration(int64), Date(object), Pulse(int64), Maxpulse(int64), Calories(float64)")
print("A quantidade de memória utilizada: aprox. 1.6+ KB")