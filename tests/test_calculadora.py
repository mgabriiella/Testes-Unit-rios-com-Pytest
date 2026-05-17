"""
Testes para o módulo calculadora
"""
import sys
import os

# Adiciona o diretório src ao path para importar calculadora
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from calculadora import somar, subtrair, multiplicar, dividir


def test_somar_dois_numeros_positivos():
    """Testa a soma de dois números positivos"""
    # ARRANGE (Preparar)
    a = 3
    b = 5
    
    # ACT (Agir)
    resultado = somar(a, b)
    
    # ASSERT (Verificar)
    assert resultado == 8


def test_somar_numero_positivo_e_negativo():
    """Testa a soma de um número positivo com um negativo"""
    # ARRANGE
    a = 10
    b = -3
    
    # ACT
    resultado = somar(a, b)
    
    # ASSERT
    assert resultado == 7


def test_somar_dois_numeros_negativos():
    """Testa a soma de dois números negativos"""
    # ARRANGE
    a = -5
    b = -3
    
    # ACT
    resultado = somar(a, b)
    
    # ASSERT
    assert resultado == -8


def test_somar_com_zero():
    """Testa a soma com zero"""
    # ARRANGE
    a = 7
    b = 0
    
    # ACT
    resultado = somar(a, b)
    
    # ASSERT
    assert resultado == 7

# ========== TESTES PARA subtrair() ==========

def test_subtrair_dois_numeros_positivos():
    """Testa a subtração de dois números positivos, esperando resultado positivo"""
    # ARRANGE
    a = 10
    b = 3

    # ACT
    resultado = subtrair(a, b)

    # ASSERT
    assert resultado == 7


def test_subtrair_com_resultado_negativo():
    """Testa a subtração onde o resultado é negativo (b maior que a)"""
    # ARRANGE
    a = 4
    b = 9

    # ACT
    resultado = subtrair(a, b)

    # ASSERT
    assert resultado == -5


def test_subtrair_envolvendo_zero():
    """Testa a subtração envolvendo zero (subtrair zero de um número)"""
    # ARRANGE
    a = 8
    b = 0

    # ACT
    resultado = subtrair(a, b)

    # ASSERT
    assert resultado == 8


# ========== TESTES PARA multiplicar() ==========

def test_multiplicar_dois_numeros_positivos():
    """Testa a multiplicação de dois números positivos"""
    # ARRANGE
    a = 6
    b = 7

    # ACT
    resultado = multiplicar(a, b)

    # ASSERT
    assert resultado == 42


def test_multiplicar_por_zero():
    """Testa a multiplicação por zero, que sempre deve resultar em zero"""
    # ARRANGE
    a = 99
    b = 0

    # ACT
    resultado = multiplicar(a, b)

    # ASSERT
    assert resultado == 0


def test_multiplicar_numeros_negativos():
    """Testa a multiplicação de dois números negativos, esperando resultado positivo"""
    # ARRANGE
    a = -4
    b = -5

    # ACT
    resultado = multiplicar(a, b)

    # ASSERT
    assert resultado == 20