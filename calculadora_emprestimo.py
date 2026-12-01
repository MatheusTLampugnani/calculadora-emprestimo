from decimal import Decimal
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


VALOR_DIA_FAIXA_1 = Decimal("2.50")
VALOR_DIA_FAIXA_2 = Decimal("5.00")
DIAS_FAIXA_1 = 10
TETO_MULTA = Decimal("150.00")


def _validar_perfil(perfil):
    if not isinstance(perfil, Perfil):
        raise ValueError("Perfil nulo ou desconhecido.")


class CalculadoraEmprestimo:
    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, tem_pendencia):
        _validar_perfil(perfil)
        if livros_atuais < 0 or livros_solicitados < 1:
            raise ValueError("Quantidade de livros inválida.")
        if tem_pendencia:
            raise RegraDeNegocioError("Usuário com pendência financeira ou livro em atraso.")
        if livros_atuais + livros_solicitados > LIMITE_LIVROS[perfil]:
            raise RegraDeNegocioError("Limite de livros simultâneos excedido.")
        return PRAZO_EM_DIAS[perfil]

    def calcular_multa(self, dias_atraso, perfil):
        if dias_atraso < 0:
            raise ValueError("Quantidade de dias de atraso não pode ser negativa.")
        _validar_perfil(perfil)
        if dias_atraso <= 3:
            return Decimal("0.00")
        if dias_atraso <= DIAS_FAIXA_1:
            multa = VALOR_DIA_FAIXA_1 * dias_atraso
        else:
            dias_excedentes = dias_atraso - DIAS_FAIXA_1
            multa = VALOR_DIA_FAIXA_1 * DIAS_FAIXA_1 + VALOR_DIA_FAIXA_2 * dias_excedentes
        return min(multa, TETO_MULTA)
