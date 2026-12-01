from enum import Enum


class Perfil(Enum):
    GRADUACAO = "graduacao"
    POS_GRADUACAO = "pos_graduacao"
    PROFESSOR = "professor"


class RegraDeNegocioError(Exception):
    """Lançada quando um empréstimo viola uma regra de negócio."""


PRAZO_EM_DIAS = {
    Perfil.GRADUACAO: 15,
    Perfil.POS_GRADUACAO: 30,
    Perfil.PROFESSOR: 45,
}


class CalculadoraEmprestimo:
    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, tem_pendencia):
        return PRAZO_EM_DIAS[perfil]
