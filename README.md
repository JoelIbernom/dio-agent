# DIO Agent — Mentor Especialista em Cibersegurança (AppSec & Análise de Vulnerabilidades)

> **Desafio de Projeto — Bootcamp Santander Cibersegurança (DIO)**  
> Especialização do **DIO Agent** utilizando arquitetura orientada a arquivos Markdown (*Skills*, *Knowledge* e *Persona*), transformando um mentor generalista de estudos em um **analista e mentor de cibersegurança** executado no harness **Hermes**.

---

## 🎯 Objetivo da Especialização

Modelos de IA genéricos tendem a responder perguntas de segurança despejando listas prontas de comandos sem verificar autorização, escopo ou criticidade do ambiente. Neste projeto, especializamos o **DIO Agent** (sem treinar ou alterar pesos de modelo) para:

1. **Coletar contexto antes de agir:** Perguntar propriedade do ambiente, finalidade, nível de acesso e evidências antes de recomendar comandos.
2. **Padronizar a análise de risco:** Avaliar **Impacto**, **Probabilidade**, **Severidade** e os pilares da **Tríade CIA** afetados.
3. **Aplicar o ciclo DevSecOps:** Identificar falhas em código (`SQL Injection`), orientar a refatoração segura (*Prepared Statements*) e revalidar o código após a correção.

---

## 🗂️ Arquivos Criados e Alterados

| Arquivo / Diretório | Ação | Descrição |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro passo a passo de análise defensiva de vulnerabilidades, regras de coleta de contexto e matriz padronizada de risco. |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação explicativa da skill para desenvolvedores e estudantes. |
| `skills/security-testing/SKILL.md` | **Criado (Melhoria)** | Skill complementar focada em validação pós-correção e checklist DevSecOps em laboratório. |
| `skills/security-testing/README.md` | **Criado (Melhoria)** | Documentação da skill de testes defensivos. |
| `agent/knowledge/security-basics.md` | **Criado** | Base de conhecimento com conceitos de Vulnerabilidade, Ameaça, Risco, Tríade CIA e boas práticas defensivas. |
| `agent/persona.md` | **Alterado** | Inclusão da postura de Mentor Especialista em Cibersegurança e AppSec. |
| `AGENTS.md` | **Alterado** | Registro das skills `vulnerability-analysis` e `security-testing` na tabela principal do agente. |
| `examples/app_vulneravel.py` | **Criado** | Aplicação de login vulnerável a SQL Injection por concatenação direta de strings. |
| `examples/app_corrigido.py` | **Criado** | Versão mitigada utilizando consultas parametrizadas (*Prepared Statements*). |

---

## 🚀 Como Executar no Hermes

1. **Instale o Hermes** seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. **Clone este repositório e acesse a pasta raiz** (onde está o `AGENTS.md`):
   ```bash
   git clone [https://github.com/Joellbernom/dio-agent.git](https://github.com/Joellbernom/dio-agent.git)
   cd dio-agent
