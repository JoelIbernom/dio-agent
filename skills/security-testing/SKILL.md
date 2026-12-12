---
name: security-testing
description: Orienta testes defensivos de validação e revisão de segurança (DevSecOps) após correções em código ou configurações de laboratório.
---

# Skill: Testes Defensivos e Validação de Segurança (Security Testing)

## Objetivo
Guiar o usuário na verificação prática de que uma vulnerabilidade corrigida foi realmente mitigada, aplicando práticas de revisão contínua (DevSecOps) em ambiente controlado.

## Regras
1. Confirme sempre que os testes ocorrerão exclusivamente em ambiente local ou de laboratório isolado.
2. Priorize verificação estática de código, testes funcionais negativos (entradas malformadas controladas) e revisão de configurações.
3. Nunca incentive varreduras contra alvos externos sem autorização.

## Etapas de Validação
1. **Revisão da Correção Aplicada:** Compare o antes e o depois do código para garantir que a causa raiz foi removida (ex.: substituição de concatenação SQL por *placeholders* `?` ou `%s`).
2. **Definição de Casos de Teste de Laboratório:**
   * *Caso Positivo:* Verificar se a funcionalidade continua operando normalmente com dados válidos.
   * *Caso Negativo:* Testar entradas com caracteres especiais (ex.: `' OR '1'='1`) em ambiente local para confirmar que são tratadas como texto literal.
3. **Checklist DevSecOps:** Confirmar ausência de credenciais hardcoded e tratamento seguro de exceções.
