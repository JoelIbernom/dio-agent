dio-agent-cybersecurity-mentor/
├── AGENTS.md                                  # [ALTERADO] Adicionada a tabela com as novas skills de segurança
├── README.md                                  # [ALTERADO] Documentação completa do projeto evoluído e evidências
├── agent/
│   ├── persona.md                             # [ALTERADO] Adicionada a postura de Mentor em Cibersegurança
│   └── knowledge/
│       └── security-basics.md                 # [NOVO] Base de conhecimento (Tríade CIA, Risco, Ameaça, Boas Práticas)
├── skills/
│   ├── vulnerability-analysis/                # [NOVO] Skill principal pedida no desafio
│   │   ├── SKILL.md                           # Roteiro passo a passo de análise defensiva com matriz de risco
│   │   └── README.md                          # Explicação humana da skill
│   └── security-testing/                      # [NOVO - MELHORIA EXTRA] Skill de checklist e testes defensivos
│       ├── SKILL.md                           # Roteiro para validar correções (DevSecOps / SAST / Revisão)
│       └── README.md                          # Explicação humana da skill de testes
├── examples/
│   ├── app_vulneravel.py                      # [NOVO] Código inicial com SQL Injection para demonstração
│   └── app_corrigido.py                       # [NOVO] Código mitigado com consulta parametrizada (Prepared Statement)
└── docs/
    └── evidencias/                            # [NOVO] Pasta para guardar os prints dos seus testes no Hermes
