# CalculadoraEmprestimo

Módulo de regras de negócio para empréstimos de uma biblioteca universitária
(elegibilidade, prazo e multa por atraso). Desenvolvido com TDD.

## Como executar

```bash
pip install pytest pytest-cov
python -m pytest -v
python -m pytest --cov=calculadora_emprestimo --cov-branch --cov-report=term-missing
```
