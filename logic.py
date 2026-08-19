from typing import Tuple, Optional
import math


def calcular_delta(a: float, b: float, c: float) -> float:
    """
    Calcula o delta (discriminante) da equação do segundo grau.
    """
    return b**2 - 4 * a * c


def calcular_raizes(a: float, b: float, c: float) -> Optional[Tuple[float, float]]:
    """
    Retorna as raízes reais da equação.
    Se não houver raízes reais, retorna None.
    """
    delta = calcular_delta(a, b, c)

    if delta < 0:
        return None

    raiz1 = (-b + math.sqrt(delta)) / (2 * a)
    raiz2 = (-b - math.sqrt(delta)) / (2 * a)

    return raiz1, raiz2


def calcular_vertice(a: float, b: float) -> float:
    """
    Calcula a coordenada x do vértice da parábola.
    """
    return -b / (2 * a)