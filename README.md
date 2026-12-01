# 🛡️ DIO Agent: Mentor de Cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para analisar vulnerabilidades como um profissional de segurança faria: perguntando o contexto antes de agir.

Este projeto parte do **DIO Agent**, o mentor de estudos com Inteligência Artificial da [DIO](https://dio.me), e acrescenta uma especialização em **análise de vulnerabilidades**. Nenhum modelo foi treinado: o agente aprende pelo que está escrito em arquivos Markdown (uma skill, um arquivo de conhecimento e uma persona).

---

## 🎯 A especialização e por quê

Um chatbot genérico, ao receber um código com falha, costuma ir direto à correção. Um profissional de segurança faz o contrário: entende o ambiente, mede o risco e só então orienta.

Por isso, o agente passou a:

- **perguntar o contexto antes de agir** (o que é o recurso, se está exposto, que dados protege, que proteções existem);
- **avaliar impacto, probabilidade e severidade** com uma escala fixa, para comparar casos diferentes;
- **orientar a correção** em vez de só entregar o patch, e checar se a pessoa entendeu;
- **não alterar arquivos sem confirmação** e **não inventar dados**, separando o que foi confirmado do que é hipótese.

Escolhi cibersegurança porque é uma área em que uma resposta apressada e confiante pode causar dano real, e isso torna visível a diferença entre responder e conduzir uma análise.

---

## 🗂️ Arquivos criados ou alterados

| Arquivo | Situação | O que é |
|---|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | novo | O roteiro que o agente segue: regras defensivas, etapas da análise e formato fixo da resposta |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | novo | Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | novo | Conceitos: vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| [`agent/persona.md`](agent/persona.md) | alterado | Seção nova "Quando o assunto é cibersegurança", com a postura de mentor de segurança |
| [`AGENTS.md`](AGENTS.md) | alterado | Linha nova na tabela de skills e o `security-basics.md` na base de conhecimento |
| [`app.py`](app.py) | novo | Código de laboratório usado nos testes (login com SQL) |
| `docs/prints/` | novo | Evidências dos testes |

O restante do repositório é o DIO Agent original.

---

## ▶️ Como rodar o agente no harness (Hermes)

1. Instale o **Hermes** seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Baixe o projeto:
   ```bash
   git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
   cd NOME-DO-REPOSITORIO
   ```
3. Rode o agente **dentro da pasta do projeto**. Aberto em outro lugar, ele não encontra os arquivos:
   ```bash
   hermes
   ```
4. Peça uma análise, por exemplo:
   ```
   Atue como especialista em AppSec. Analise o app.py:
   1. Encontre a falha.
   2. Explique como ela seria explorada.
   3. Cite a técnica correspondente do MITRE ATT&CK.
   4. Reescreva o código corrigido.
   ```

O agente lê o `AGENTS.md`, percebe que o pedido é de segurança e segue a skill `vulnerability-analysis`. Se você alterar a skill, a persona ou o `AGENTS.md`, **reinicie o Hermes** para ele recarregar os arquivos.

---

## ✨ Melhoria escolhida: saída sempre no mesmo formato

Toda análise segue a mesma ordem e a mesma escala, para que casos diferentes possam ser comparados:

1. Resumo em linguagem simples
2. Falha encontrada
3. Como seria explorada (nível conceitual) e técnica MITRE ATT&CK
4. Avaliação: impacto, probabilidade e severidade
5. Como corrigir
6. Hipóteses e o que ainda não foi verificado

A severidade vem da combinação de impacto e probabilidade:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

Se faltar contexto, o agente escreve "não classificado" e diz o que falta, em vez de chutar.

---

## 🧪 Evidências

Todos os testes usam apenas código e servidores de laboratório próprios.

### 1. Sem a skill

O agente foi direto à análise e **editou o `app.py` sozinho**, sem perguntar nada.

![Análise antes da skill](docs/prints/01-analise-antes-da-skill.png)

### 2. Com a skill (primeira versão)

O agente já leu a skill, a persona e o `security-basics.md`, e passou a usar o formato fixo. Mas ainda editava o arquivo sem pedir.

![Análise com a skill, primeira versão](docs/prints/02-analise-com-skill.png)

### 3. Com a skill ajustada

Depois de reforçar as regras no `SKILL.md`, o agente **pergunta o contexto antes de analisar** e não altera nenhum arquivo.

![Pergunta de contexto](docs/prints/03-analise-com-skill.png)

### 4. Análise final e verificação do entendimento

Com o contexto (app local, de laboratório), o agente classificou impacto, probabilidade e severidade, mostrou o código corrigido **sem aplicá-lo** e fez uma pergunta para checar se o conceito foi entendido.

![Análise final com a skill](docs/prints/04-analise-com-skill.png)

### 5. Validação da correção

Depois de trocar a concatenação por consulta parametrizada, uma nova varredura, sem alterar arquivos, confirmou que o SQL Injection foi mitigado. A revisão também encontrou um erro de cópia no arquivo (uma linha com a palavra `python`), que foi corrigido.

![Validação](docs/prints/05-validacao.png)

### 6. Servidor Ubuntu de laboratório

Em um cenário de infraestrutura, o agente perguntou o contexto antes de sugerir qualquer comando, em vez de despejar uma lista genérica de verificações.

![Servidor Ubuntu](docs/prints/06-ubuntu-contexto.png)

---

## 📚 O que o projeto me ensinou

- Uma skill é um roteiro em Markdown, e regras escritas de forma vaga perdem para os hábitos do harness. O agente só parou de editar arquivos quando a regra ficou explícita.
- Parâmetros (`?`) protegem contra SQL Injection porque separam o comando dos dados, e não por causa da tupla em si.
- Uma análise honesta diz o que não foi verificado.

---

## 🧩 As skills do agente

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o portfólio e o GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder |
| **[Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md)** | **Nova.** Conduz a análise de uma falha de segurança, perguntando o contexto antes |

---

## 🗂️ Estrutura do repositório

```
dio-agent-cybersec/
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── app.py                             Código de laboratório usado nos testes
├── agent/
│   ├── persona.md                     Personalidade e tom (com a seção de segurança)
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md         Fundamentos de cibersegurança
├── skills/
│   ├── ... (skills originais)
│   └── vulnerability-analysis/
│       ├── SKILL.md                   O roteiro que o agente segue
│       └── README.md                  Explicação para pessoas
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── prints/                        Evidências dos testes
```

---

## ⚠️ Aviso

Esta skill é **defensiva e educacional**. Use apenas em código e servidores seus, de laboratório, ou com autorização. O agente não ataca sistemas de terceiros, não escreve malware nem exploits e nunca afirma que um sistema está "seguro": só diz o que foi e o que não foi verificado.

---

## 🙌 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da DIO.
