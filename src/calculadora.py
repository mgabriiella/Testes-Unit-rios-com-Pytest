"""
Módulo calculadora - Funções matemáticas básicas
"""

def somar(a, b):
    """
    Soma dois números.
    
    Args:
        a: Primeiro número
        b: Segundo número
    
    Returns:
        A soma de a e b
    """
    return a + b


def subtrair(a, b):
    """
    Subtrai b de a.
    
    Args:
        a: Número do qual subtrair
        b: Número a subtrair
    
    Returns:
        A diferença entre a e b
    """
    return a - b


def multiplicar(a, b):
    """
    Multiplica dois números.
    
    Args:
        a: Primeiro número
        b: Segundo número
    
    Returns:
        O produto de a e b
    """
    return a * b


def dividir(a, b):
    """
    Divide a por b.
    
    Args:
        a: Dividendo
        b: Divisor
    
    Returns:
        O quociente de a dividido por b
    
    Raises:
        ValueError: Se b for zero
    """
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b