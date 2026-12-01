from decimal import Decimal

import pytest

from calculadora_emprestimo import CalculadoraEmprestimo, Perfil, RegraDeNegocioError


@pytest.fixture
def calculadora():
    return CalculadoraEmprestimo()


def test_graduacao_recebe_prazo_de_15_dias(calculadora):
    # Arrange
    perfil = Perfil.GRADUACAO

    # Act
    prazo = calculadora.validar_emprestimo(perfil, livros_atuais=0, livros_solicitados=1, tem_pendencia=False)

    # Assert
    assert prazo == 15


def test_pos_graduacao_recebe_prazo_de_30_dias(calculadora):
    # Arrange
    perfil = Perfil.POS_GRADUACAO

    # Act
    prazo = calculadora.validar_emprestimo(perfil, livros_atuais=0, livros_solicitados=1, tem_pendencia=False)

    # Assert
    assert prazo == 30


def test_professor_recebe_prazo_de_45_dias(calculadora):
    # Arrange
    perfil = Perfil.PROFESSOR

    # Act
    prazo = calculadora.validar_emprestimo(perfil, livros_atuais=0, livros_solicitados=1, tem_pendencia=False)

    # Assert
    assert prazo == 45


@pytest.mark.parametrize(
    "perfil, livros_atuais, livros_solicitados",
    [
        (Perfil.GRADUACAO, 2, 1),      # exatamente no limite (3)
        (Perfil.POS_GRADUACAO, 4, 1),  # exatamente no limite (5)
        (Perfil.PROFESSOR, 9, 1),      # exatamente no limite (10)
    ],
)
def test_emprestimo_dentro_do_limite_e_aceito(calculadora, perfil, livros_atuais, livros_solicitados):
    # Arrange
    tem_pendencia = False
    prazo_esperado = {Perfil.GRADUACAO: 15, Perfil.POS_GRADUACAO: 30, Perfil.PROFESSOR: 45}[perfil]

    # Act
    prazo = calculadora.validar_emprestimo(perfil, livros_atuais, livros_solicitados, tem_pendencia)

    # Assert
    assert prazo == prazo_esperado


@pytest.mark.parametrize(
    "perfil, livros_atuais, livros_solicitados",
    [
        (Perfil.GRADUACAO, 2, 2),      # 4 > 3
        (Perfil.POS_GRADUACAO, 4, 2),  # 6 > 5
        (Perfil.PROFESSOR, 9, 2),      # 11 > 10
    ],
)
def test_emprestimo_acima_do_limite_e_recusado(calculadora, perfil, livros_atuais, livros_solicitados):
    # Arrange
    tem_pendencia = False

    # Act / Assert
    with pytest.raises(RegraDeNegocioError):
        calculadora.validar_emprestimo(perfil, livros_atuais, livros_solicitados, tem_pendencia)


def test_usuario_com_pendencia_tem_emprestimo_recusado_mesmo_dentro_do_limite(calculadora):
    # Arrange
    perfil = Perfil.GRADUACAO
    tem_pendencia = True

    # Act / Assert
    with pytest.raises(RegraDeNegocioError):
        calculadora.validar_emprestimo(perfil, livros_atuais=0, livros_solicitados=1, tem_pendencia=tem_pendencia)


@pytest.mark.parametrize(
    "dias_atraso, multa_esperada",
    [
        (0, Decimal("0.00")),    # início da faixa de isenção
        (3, Decimal("0.00")),    # fim da faixa de isenção
        (4, Decimal("10.00")),   # 4 dias x R$2,50, contando desde o 1º dia
        (10, Decimal("25.00")),   # fim da faixa de R$2,50/dia
        (11, Decimal("30.00")),  # 10 x R$2,50 + 1 x R$5,00
        (20, Decimal("75.00")),  # 25,00 + 10 x R$5,00
    ],
)
def test_calculo_de_multa_por_faixa_de_atraso(calculadora, dias_atraso, multa_esperada):
    # Arrange
    perfil = Perfil.GRADUACAO

    # Act
    multa = calculadora.calcular_multa(dias_atraso, perfil)

    # Assert
    assert multa == multa_esperada


@pytest.mark.parametrize(
    "dias_atraso, multa_esperada",
    [
        (34, Decimal("145.00")),  # logo abaixo do teto
        (35, Decimal("150.00")),  # primeiro dia em que a multa atinge o teto
        (36, Decimal("150.00")),  # acima do teto: valor limitado
        (100, Decimal("150.00")),  # atraso muito longo: continua limitado
    ],
)
def test_multa_nunca_ultrapassa_o_teto_de_150_reais(calculadora, dias_atraso, multa_esperada):
    # Arrange
    perfil = Perfil.PROFESSOR

    # Act
    multa = calculadora.calcular_multa(dias_atraso, perfil)

    # Assert
    assert multa == multa_esperada


def test_multa_com_dias_negativos_lanca_value_error(calculadora):
    # Arrange
    dias_atraso = -1

    # Act / Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(dias_atraso, Perfil.GRADUACAO)


@pytest.mark.parametrize("perfil_invalido", [None, "graduacao", "bibliotecario"])
def test_multa_com_perfil_nulo_ou_desconhecido_lanca_value_error(calculadora, perfil_invalido):
    # Arrange
    dias_atraso = 5

    # Act / Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(dias_atraso, perfil_invalido)


@pytest.mark.parametrize(
    "livros_atuais, livros_solicitados",
    [
        (-1, 1),  # quantidade atual negativa
        (0, 0),   # solicitação de zero livros não é um empréstimo
        (0, -2),  # solicitação negativa
    ],
)
def test_validar_emprestimo_com_quantidade_de_livros_invalida_lanca_value_error(
    calculadora, livros_atuais, livros_solicitados
):
    # Arrange
    perfil = Perfil.GRADUACAO

    # Act / Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(perfil, livros_atuais, livros_solicitados, tem_pendencia=False)


def test_validar_emprestimo_com_perfil_nulo_lanca_value_error(calculadora):
    # Arrange
    perfil = None

    # Act / Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(perfil, livros_atuais=0, livros_solicitados=1, tem_pendencia=False)
