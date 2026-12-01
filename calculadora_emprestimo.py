from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class Perfil(Enum):
    GRADUACAO = "graduacao"
    POS_GRADUACAO = "pos_graduacao"
    PROFESSOR = "professor"


class RegraDeNegocioError(Exception):
    """Lançada quando um empréstimo viola uma regra de negócio."""


@dataclass(frozen=True)
class RegrasPerfil:
    limite_livros: int
    prazo_dias: int


REGRAS_POR_PERFIL = {
    Perfil.GRADUACAO: RegrasPerfil(limite_livros=3, prazo_dias=15),
    Perfil.POS_GRADUACAO: RegrasPerfil(limite_livros=5, prazo_dias=30),
    Perfil.PROFESSOR: RegrasPerfil(limite_livros=10, prazo_dias=45),
}

DIAS_ISENCAO = 3
DIAS_TARIFA_BASE = 10
VALOR_DIA_TARIFA_BASE = Decimal("2.50")
VALOR_DIA_EXCEDENTE = Decimal("5.00")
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

        regras = REGRAS_POR_PERFIL[perfil]
        if livros_atuais + livros_solicitados > regras.limite_livros:
            raise RegraDeNegocioError("Limite de livros simultâneos excedido.")
        return regras.prazo_dias

    def calcular_multa(self, dias_atraso, perfil):
        if dias_atraso < 0:
            raise ValueError("Quantidade de dias de atraso não pode ser negativa.")
        _validar_perfil(perfil)

        if dias_atraso <= DIAS_ISENCAO:
            return Decimal("0.00")
        if dias_atraso <= DIAS_TARIFA_BASE:
            multa = VALOR_DIA_TARIFA_BASE * dias_atraso
        else:
            dias_excedentes = dias_atraso - DIAS_TARIFA_BASE
            multa = VALOR_DIA_TARIFA_BASE * DIAS_TARIFA_BASE + VALOR_DIA_EXCEDENTE * dias_excedentes
        return min(multa, TETO_MULTA)
