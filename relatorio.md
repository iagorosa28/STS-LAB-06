# Relatório - Atividade 06

## Resultados dos testes

Foram implementados testes de unidade, integração e test doubles para o sistema de calculadora com repositório de histórico.

### Testes de unidade

Os testes de unidade validaram:

- entrada e saída das operações matemáticas;
- atualização do último resultado;
- rejeição de tipos inválidos;
- comportamento em valores limite;
- tratamento de divisão por zero;
- mensagens de erro;
- fluxos de controle dos métodos.

Total executado em `test_unidade.py`: 36 testes, todos aprovados.

### Testes de integração

Os testes de integração validaram a comunicação entre `Calculadora` e `HistoricoRepositorio`, incluindo:

- operações sequenciais;
- registro correto do histórico;
- limpeza do histórico;
- ordem das operações salvas;
- total de registros;
- retorno completo da listagem.

Total executado em `test_integracao.py`: 6 testes, todos aprovados.

### Testes com stub e mock

Os testes com test doubles validaram:

- uso de stub para isolar a calculadora do repositório real;
- uso de mock para verificar se o método `salvar()` foi chamado corretamente;
- detecção do bug intencional no método `potencia`.

Total executado em `test_doubles.py`: 12 testes, todos aprovados após a correção do bug.

O bug encontrado estava no método `potencia()`. O cálculo era feito corretamente, mas o histórico da operação era salvo com o operador errado: em vez de registrar potência, o código registrava multiplicação. Assim, uma operação como `2 ^ 3 = 8` era salva como `2 * 3 = 8`. Esse problema foi identificado com um teste mock que verificava o argumento enviado ao método `salvar()`, e foi corrigido ajustando a string registrada no histórico.

### Resultado geral

Ao final, todos os testes do projeto passaram com sucesso:

- 54 testes executados
- 54 testes aprovados
- 0 falhas

---

## Cobertura obtida

A cobertura foi medida com `coverage.py`.

### Resultado final

- `src/calculadora.py`: 100%
- `src/repositorio.py`: 100%
- cobertura total do projeto: 99%

### Linhas não cobertas

As únicas linhas não cobertas foram:

- `tests/test_doubles.py`, linha 76
- `tests/test_integracao.py`, linha 65
- `tests/test_unidade.py`, linha 183

Essas linhas correspondem aos blocos:

```python
if __name__ == "__main__":
    unittest.main()
```
