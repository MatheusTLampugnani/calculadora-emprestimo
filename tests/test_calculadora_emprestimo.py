import pytest

from calculadora_emprestimo import CalculadoraEmprestimo, Perfil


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
