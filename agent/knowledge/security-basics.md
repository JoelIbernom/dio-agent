# Fundamentos de Segurança da Informação (Security Basics)

Base conceitual utilizada pelo agente para orientar estudantes e profissionais na análise defensiva de sistemas e aplicações.

## 1. Conceitos Fundamentais
* **Ativo (Asset):** Qualquer recurso de valor para a organização ou sistema (bancos de dados, servidores, credenciais, código-fonte, disponibilidade de um serviço).
* **Vulnerabilidade (Vulnerability):** Fraqueza ou falha no design, implementação, configuração ou operação de um sistema que pode ser explorada por uma ameaça (ex.: concatenação direta de entrada do usuário em query SQL).
* **Ameaça (Threat):** Qualquer agente, circunstância ou evento com potencial de explorar uma vulnerabilidade e causar dano a um ativo.
* **Risco (Risk):** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ($\text{Risco} = \text{Probabilidade} \times \text{Impacto}$).

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)
1. **Confidencialidade:** Garante que a informação seja acessada apenas por pessoas ou sistemas autorizados.
2. **Integridade:** Garante a exatidão e confiabilidade dos dados, impedindo alterações não autorizadas.
3. **Disponibilidade:** Garante que sistemas e dados estejam acessíveis aos usuários autorizados sempre que necessário.

## 3. Matriz Padronizada de Risco
* **Impacto (`Baixo` | `Médio` | `Alto` | `Crítico`):** Extensão do dano técnico ou operacional caso a falha seja explorada.
* **Probabilidade (`Baixa` | `Média` | `Alta`):** Facilidade de exploração e nível de exposição do ativo.
* **Severidade (`Baixa` | `Média` | `Alta` | `Crítico`):** Classificação consolidada que define a prioridade de correção.

## 4. Boas Práticas Defensivas
* **Consultas Parametrizadas (Prepared Statements):** Nunca concatenar entradas de usuário diretamente em comandos SQL.
* **Princípio do Menor Privilégio:** Conceder apenas as permissões estritamente necessárias a usuários e processos.
* **Superfície de Ataque Mínima:** Expor apenas portas e serviços essenciais protegidos por firewall.
* **Validação Contínua (DevSecOps):** Sempre reavaliar o código ou servidor após aplicar uma correção.
