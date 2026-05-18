# Testes adicionais para operações matemáticas


def test_subtracao_basica_entre_inteiros():
    """Verifica a subtração entre dois valores inteiros positivos"""

    # ARRANGE
    numero1 = 15
    numero2 = 9

    # ACT
    resultado_final = subtrair(numero1, numero2)

    # ASSERT
    assert resultado_final == 6


def test_subtracao_gerando_numero_negativo():
    """Confirma se a função retorna resultado negativo corretamente"""

    # ARRANGE
    numero1 = 2
    numero2 = 7

    # ACT
    resultado_final = subtrair(numero1, numero2)

    # ASSERT
    assert resultado_final == -5


def test_subtracao_com_valor_zero():
    """Testa o comportamento da subtração utilizando zero"""

    # ARRANGE
    numero1 = 0
    numero2 = 4

    # ACT
    resultado_final = subtrair(numero1, numero2)

    # ASSERT
    assert resultado_final == -4


def test_multiplicacao_entre_positivos():
    """Verifica multiplicação entre números positivos"""

    # ARRANGE
    valor_a = 6
    valor_b = 3

    # ACT
    resultado_final = multiplicar(valor_a, valor_b)

    # ASSERT
    assert resultado_final == 18


def test_multiplicacao_com_zero():
    """Confirma se qualquer número multiplicado por zero resulta em zero"""

    # ARRANGE
    valor_a = 12
    valor_b = 0

    # ACT
    resultado_final = multiplicar(valor_a, valor_b)

    # ASSERT
    assert resultado_final == 0


def test_multiplicacao_de_negativos():
    """Testa multiplicação entre dois números negativos"""

    # ARRANGE
    valor_a = -2
    valor_b = -9

    # ACT
    resultado_final = multiplicar(valor_a, valor_b)

    # ASSERT
    assert resultado_final == 18
