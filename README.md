# CalculadoraEmprestimo

Módulo de regras de negócio para uma biblioteca universitária. Cuida de duas coisas:

- **Elegibilidade e prazo de empréstimo** (RF01): aceita ou recusa um empréstimo e informa o prazo de devolução.
- **Multa por atraso** (RF02): calcula o valor da multa a partir dos dias de atraso.

Desenvolvido com TDD, em Python 3 e pytest.

## Regras implementadas

| Perfil | Limite de livros | Prazo |
|---|---|---|
| Graduação | 3 | 15 dias |
| Pós-graduação | 5 | 30 dias |
| Professor | 10 | 45 dias |

Empréstimos são recusados (`RegraDeNegocioError`) quando o usuário tem pendência financeira ou livro em atraso, ou quando a soma dos livros atuais com os solicitados passa do limite.

Multa por dias de atraso:

- 0 a 3 dias: sem multa.
- 4 a 10 dias: R$ 2,50 por dia, contando desde o primeiro dia.
- Acima de 10 dias: R$ 25,00 pelos 10 primeiros dias, mais R$ 5,00 por dia excedente.
- Teto: R$ 150,00.


## Como executar

Requisitos: Python 3.10 ou superior.

```bash
pip install pytest pytest-cov
```

Rodar os testes:

```bash
python -m pytest -v
```

## Uso

```python
from calculadora_emprestimo import CalculadoraEmprestimo, Perfil

calc = CalculadoraEmprestimo()

prazo = calc.validar_emprestimo(Perfil.GRADUACAO, livros_atuais=1, livros_solicitados=2, tem_pendencia=False)
# prazo == 15

multa = calc.calcular_multa(dias_atraso=11, perfil=Perfil.GRADUACAO)
# multa == Decimal("30.00")
```
