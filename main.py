import requests

from logic import calcular_raizes, calcular_delta, calcular_vertice


def obter_coeficiente(nome: str) -> float:
    while True:
        try:
            return float(input(f"Digite o valor de {nome}: "))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def main():
    print("=== Calculadora de Equação do 2º Grau ===")

    a = obter_coeficiente("a")
    
    if a == 0:
        print("O coeficiente 'a' não pode ser zero.")
        return

    b = obter_coeficiente("b")
    c = obter_coeficiente("c")

    delta = calcular_delta(a, b, c)
    print(f"\nDelta: {delta}")

    raizes = calcular_raizes(a, b, c)

    if raizes is None:
        print("A equação não possui raízes reais.")
    else:
        x1, x2 = raizes
        print(f"Raízes: {x1:.2f} e {x2:.2f}")

    vertice = calcular_vertice(a, b)
    print(f"Vértice (x): {vertice:.2f}")


if __name__ == "__main__":
    main()