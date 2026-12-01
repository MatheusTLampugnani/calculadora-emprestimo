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

    # Act
    prazo = calculadora.validar_emprestimo(perfil, livros_atuais, livros_solicitados, tem_pendencia)

    # Assert
    assert prazo > 0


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
