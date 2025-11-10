# Centímetros, milímetros e quilômetros.
# Mostre todos os resultados formatados.
# Exemplo: 1.5m → 150cm | 1500mm | 0.0015km.

resultado= float(input(f"Digite um valor em metros:"))
print(f"seu valor em centímetros, milímetros e quilometros são respectivamente: {resultado*100}cm, {resultado*1000}mm, e {resultado/1000}")