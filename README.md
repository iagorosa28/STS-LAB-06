# Projeto Calculadora

Atividade 06 da disciplina **CC8550 — Simulação e Teste de Software**.

## Objetivo

Desenvolver testes de **unidade**, **integração** e **test doubles** para um sistema de calculadora com repositório de histórico.

## O que foi feito

- implementação dos testes de unidade da `Calculadora`;
- implementação dos testes de integração entre `Calculadora` e `HistoricoRepositorio`;
- implementação de testes com **stub** e **mock**;
- identificação e correção do bug intencional no método `potencia()`;
- medição de cobertura com `coverage.py`.

## Estrutura do projeto

```text
projeto_calculadora/
├── src/
│   ├── calculadora.py
│   └── repositorio.py
├── tests/
│   ├── __init__.py
│   ├── test_unidade.py
│   ├── test_integracao.py
│   └── test_doubles.py
├── requirements.txt
├── README.md
└── relatorio.md
```

## Instalação

Com o ambiente virtual ativado, instale as dependências com:

```bash
pip install -r requirements.txt
```

## Como rodar os testes

### Rodar todos os testes

```bash
python -m unittest discover tests -v
```

### Rodar apenas os testes de unidade

```bash
python -m unittest tests/test_unidade.py -v
```

### Rodar apenas os testes de integração

```bash
python -m unittest tests/test_integracao.py -v
```

### Rodar apenas os testes de doubles

```bash
python -m unittest tests/test_doubles.py -v
```

## Cobertura de testes

### Executar os testes com cobertura

```bash
coverage run -m unittest discover tests
```

### Mostrar relatório de cobertura no terminal

```bash
coverage report -m
```

### Gerar relatório HTML

```bash
coverage html
```

O relatório em HTML será gerado na pasta `htmlcov/`.
