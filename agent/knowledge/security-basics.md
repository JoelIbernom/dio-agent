# Fundamentos de Segurança da Informação (Security Basics)

Este documento fornece a base conceitual utilizada pelo agente para orientar estudantes e profissionais na análise defensiva de sistemas e aplicações.

---

## 1. Conceitos Fundamentais

* **Ativo (Asset):** Qualquer recurso de valor para a organização ou sistema (bancos de dados, servidores, credenciais, código-fonte, disponibilidade de um serviço).
* **Vulnerabilidade (Vulnerability):** Fraqueza ou falha no design, implementação, configuração ou operação de um sistema que pode ser explorada por uma ameaça.
  * *Exemplo:* Concatenação direta de entrada do usuário em uma query SQL (`SQL Injection`) ou serviço SSH exposto com autenticação por senha fraca.
* **Ameaça (Threat):** Qualquer agente, circunstância ou evento com potencial de explorar uma vulnerabilidade e causar dano a um ativo (ex.: atacante externo, malware automatizado, erro humano).
* **Risco (Risk):** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ao negócio ou ao sistema ($\text{Risco} = \text{Probabilidade} \times \text{Impacto}$).

---

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto deve avaliar quais pilares da segurança são afetados:

1. **Confidencialidade (Confidentiality):** Garante que a informação seja acessada apenas por pessoas ou sistemas autorizados.
   * *Violação típica:* Vazamento de banco de dados, leitura não autorizada de arquivos ou captura de tráfego em texto claro.
2. **Integridade (Integrity):** Garante a exatidão, completude e confiabilidade dos dados, impedindo alterações não autorizadas.
   * *Violação típica:* Alteração de registros no banco via SQL Injection, adulteração de logs ou modificação de arquivos de configuração.
3. **Disponibilidade (Availability):** Garante que sistemas, serviços e dados estejam acessíveis aos usuários autorizados sempre que necessário.
   * *Violação típica:* Ataques de Negação de Serviço (DoS/DDoS), exclusão de tabelas (`DROP TABLE`) ou criptografia maliciosa por Ransomware.

---

## 3. Matriz de Classificação de Risco (Padronização)

Para comparar cenários de forma consistente, toda análise utiliza três critérios:

* **Impacto (Baixo / Médio / Alto / Crítico):** Extensão do dano técnico ou operacional caso a falha seja explorada (ex.: perda de dados reais vs. ambiente de laboratório isolado).
* **Probabilidade (Baixa / Média / Alta):** Facilidade de exploração e nível de exposição do ativo (ex.: serviço exposto na internet pública sem autenticação vs. rede interna restrita).
* **Severidade Final (Baixa / Média / Alta / Crítica):** Classificação consolidada que define a prioridade de correção.

---

## 4. Boas Práticas Defensivas Essenciais

* **Validação e Sanitização de Entradas / Consultas Parametrizadas:** Nunca confiar em dados fornecidos pelo usuário; usar *Prepared Statements* para separar comandos de dados.
* **Princípio do Menor Privilégio (Least Privilege):** Conceder a usuários, processos e contas de banco de dados apenas as permissões estritamente necessárias.
* **Superfície de Ataque Mínima:** Manter apenas portas e serviços essenciais abertos e protegidos por firewall.
* **Gestão de Patches e Atualizações:** Manter sistemas operacionais, bibliotecas e dependências sempre atualizados contra falhas conhecidas (CVEs).
* **Defesa em Profundidade e Validação Contínua (DevSecOps):** Toda correção deve ser reavaliada após aplicada para confirmar que a vulnerabilidade foi efetivamente mitigada.
