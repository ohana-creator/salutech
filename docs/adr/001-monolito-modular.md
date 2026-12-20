# ADR-001: Monólito modular

- **Estado:** aceite
- **Data:** 2026-12-20

## Contexto

A fase 1 é uma prova de conceito com dados sintéticos, desenvolvida por uma só pessoa em cerca de 140 horas. O sistema tem de provar o fluxo entre duas unidades de saúde e uma cadeia de auditoria que grava na mesma transação que a operação de negócio.

## Decisão

Uma única aplicação FastAPI e uma única base de dados PostgreSQL, organizada em módulos internos por domínio (`unidades`, `pacientes`, `atendimentos`, `audit`, `security`). Os módulos falam entre si por funções de serviço e não acedem às tabelas uns dos outros.

## Alternativas consideradas

- **Microsserviços desde o início:** acrescentam falhas de rede, vários deploys e transações distribuídas, sem um problema medido que o justifique com uma só pessoa a operar.
- **Monólito sem fronteiras (camadas técnicas, tudo misturado):** é rápido de começar, mas torna caro dividir mais tarde.

## Consequências

- Um deploy, um artefacto e menos pontos de falha na demonstração.
- A operação de negócio e a entrada de auditoria gravam na mesma transação, o que seria difícil de garantir entre serviços.
- Tudo escala em conjunto, e as fronteiras entre módulos dependem de disciplina, porque nada as impõe tecnicamente.

## Quando rever

Quando uma parte (por exemplo a sincronização em lote) precisar de escalar ou de ser desenvolvida de forma independente, ou quando houver mais do que uma equipa a trabalhar no código.
