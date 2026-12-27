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

def ler_numero():
    while True:
        try:
            return float(input("Valor: "))
        except ValueError:
            print("Erro: escreve um número, por exemplo 10 ou 2.5.")

def main():
    while True:
        print("\n1 - Quilómetros para milhas")
        print("2 - Milhas para quilómetros")
        print("3 - Quilogramas para libras")
        print("4 - Libras para quilogramas")
        print("5 - Celsius para Fahrenheit")
        print("6 - Fahrenheit para Celsius")
        print("7 - Sair")
        opcao = input("Escolhe uma opção: ")

        if opcao == "7":
            print("Até já!")
            break

        if opcao not in ["1", "2", "3", "4", "5", "6"]:
            print("Opção inválida.")
            continue

        valor = ler_numero()

        if opcao == "1":
            print(f"{valor} km = {km_para_milhas(valor):.2f} milhas")
        elif opcao == "2":
            print(f"{valor} milhas = {milhas_para_km(valor):.2f} km")
        elif opcao == "3":
            print(f"{valor} kg = {kg_para_libras(valor):.2f} libras")
        elif opcao == "4":
            print(f"{valor} libras = {libras_para_kg(valor):.2f} kg")
        elif opcao == "5":
            print(f"{valor} °C = {celsius_para_fahrenheit(valor):.2f} °F")
        elif opcao == "6":
            print(f"{valor} °F = {fahrenheit_para_celsius(valor):.2f} °C")

if __name__ == "__main__":
    main()
