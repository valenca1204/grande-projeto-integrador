# Diff da Matriz Risco → Teste

## Atualização Release 2

|          Risco               |  Teste Anterior   |                Teste Atual                       |
|------------------------------|-------------------|--------------------------------------------------|
| Falha ao carregar sensores   | Cobertura parcial | Teste de integração validando tratamento de erro |
| Alertas incorretos           | Não coberto       | Teste unitário do painel de alertas              |
| Navegação quebrada           | Não coberto       | Teste E2E completo                               |
| Histórico inconsistente      | Cobertura parcial | Teste de integração do fluxo de histórico        |
| Leitura fora da faixa física | Não coberto       | Teste pytest em `tests/test_estatisticas_faixa_fisica.py`, validando que 213 °C é descartado dos agregados e que 59 °C continua sendo contado                    |

## Observação

Substituir pelos riscos reais definidos na atividade A1.6.
Manter este documento versionado para evidenciar a evolução da rastreabilidade.
