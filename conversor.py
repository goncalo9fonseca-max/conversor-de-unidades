def km_para_milhas(km):
    return km * 0.621371

def milhas_para_km(milhas):
    return milhas / 0.621371

def kg_para_libras(kg):
    return kg * 2.20462

def libras_para_kg(libras):
    return libras / 2.20462

def celsius_para_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_para_celsius(f):
    return (f - 32) * 5 / 9

def metros_para_pes(metros):
    return metros * 3.28084

def pes_para_metros(pes):
    return pes / 3.28084

def litros_para_galoes(litros):
    return litros * 0.264172

def galoes_para_litros(galoes):
    return galoes / 0.264172

# Cada opção guarda: unidade de origem, unidade de destino e a função de conversão
CONVERSOES = {
    "1": ("km", "milhas", km_para_milhas),
    "2": ("milhas", "km", milhas_para_km),
    "3": ("kg", "libras", kg_para_libras),
    "4": ("libras", "kg", libras_para_kg),
    "5": ("°C", "°F", celsius_para_fahrenheit),
    "6": ("°F", "°C", fahrenheit_para_celsius),
    "7": ("metros", "pés", metros_para_pes),
    "8": ("pés", "metros", pes_para_metros),
    "9": ("litros", "galões", litros_para_galoes),
    "10": ("galões", "litros", galoes_para_litros),
}

def ler_numero():
    while True:
        try:
            return float(input("Valor: "))
        except ValueError:
            print("Erro: escreve um número, por exemplo 10 ou 2.5.")

def main():
    while True:
        print()
        for chave, (origem, destino, _) in CONVERSOES.items():
            print(f"{chave} - {origem} para {destino}")
        print("0 - Sair")
        opcao = input("Escolhe uma opção: ").strip()

        if opcao == "0":
            print("Até já!")
            break
        if opcao not in CONVERSOES:
            print("Opção inválida.")
            continue

        origem, destino, funcao = CONVERSOES[opcao]
        valor = ler_numero()
        print(f"{valor} {origem} = {funcao(valor):.2f} {destino}")

if __name__ == "__main__":
    main()
