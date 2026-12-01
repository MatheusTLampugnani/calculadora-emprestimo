from enum import Enum


class Perfil(Enum):
    GRADUACAO = "graduacao"
    POS_GRADUACAO = "pos_graduacao"
    PROFESSOR = "professor"


class RegraDeNegocioError(Exception):
    """Lançada quando um empréstimo viola uma regra de negócio."""


class CalculadoraEmprestimo:
    pass
