temperatura_celsius_str = input("Qual a temperatura em Celsius? ")
temperatura_celsius = float (temperatura_celsius_str.replace(',','.'))

temperatura_fahrenheit = (temperatura_celsius * 9/5) + 32

#saida:
print(f"A temperatura de {temperatura_celsius:.2f}°C equivale a {temperatura_fahrenheit:.2f}°F.")

