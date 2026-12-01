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

LIMITE_LIVROS = {
    Perfil.GRADUACAO: 3,
    Perfil.POS_GRADUACAO: 5,
    Perfil.PROFESSOR: 10,
}


class CalculadoraEmprestimo:
    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, tem_pendencia):
        if tem_pendencia:
            raise RegraDeNegocioError("Usuário com pendência financeira ou livro em atraso.")
        if livros_atuais + livros_solicitados > LIMITE_LIVROS[perfil]:
            raise RegraDeNegocioError("Limite de livros simultâneos excedido.")
        return PRAZO_EM_DIAS[perfil]
