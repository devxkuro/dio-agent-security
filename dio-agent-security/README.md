# DIO Agent — Especialização em Análise de Vulnerabilidades

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
> para atuar como **mentor de cibersegurança**: em vez de responder
> direto, o agente entende o contexto, avalia impacto, probabilidade e
> severidade, e orienta a correção — do jeito que um profissional de
> AppSec faria numa revisão real.

Nenhum modelo foi treinado. Toda a especialização vem de **arquivos em
Markdown**: uma skill nova, um arquivo de conhecimento e ajustes na
persona e na tabela de skills do agente.

---

## Índice

1. [A especialização e por quê](#a-especialização-e-por-quê)
2. [Arquivos criados ou alterados](#arquivos-criados-ou-alterados)
3. [Como rodar o agente (harness Hermes)](#como-rodar-o-agente-harness-hermes)
4. [Passo a passo do teste](#passo-a-passo-do-teste)
5. [Melhoria escolhida](#melhoria-escolhida)
6. [Evidências](#evidências)

---

## A especialização e por quê

Escolhi dar ao DIO Agent uma **skill de análise de vulnerabilidades**
(`vulnerability-analysis`). A ideia veio de um problema comum em quem
está aprendendo segurança: ou se copia a correção sem entender o
motivo, ou se pede um "exploit pronto" sem pensar em contexto
(ambiente, autorização, exposição real).

Por isso, a skill força o agente a:

- **Perguntar o contexto antes de agir** (onde isso roda, quem tem
  acesso, existe autorização para testar?);
- **Nomear a vulnerabilidade tecnicamente** e relacioná-la, quando
  possível, a **OWASP Top 10**, **CWE** e **MITRE ATT&CK**;
- **Avaliar sempre no mesmo formato** — impacto, probabilidade e
  severidade — para que diferentes casos possam ser comparados;
- **Explicar o raciocínio da correção**, em vez de só entregar o
  código corrigido;
- **Validar a correção** com uma nova avaliação, confirmando que o
  risco foi mitigado.

A skill é um **roteiro de perguntas e etapas**, não uma lista de
respostas prontas — cada caso é analisado em cima do contexto real
trazido pela pessoa.

---

## Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](./skills/vulnerability-analysis/SKILL.md) | O roteiro que o agente efetivamente segue: perguntas de contexto, etapas de análise, formato fixo de avaliação (impacto/probabilidade/severidade), regras do que nunca fazer. |
| [`skills/vulnerability-analysis/README.md`](./skills/vulnerability-analysis/README.md) | Explicação da skill para humanos: o que é, por que existe, quando é acionada. |
| [`agent/knowledge/security-basics.md`](./agent/knowledge/security-basics.md) | Base conceitual: vulnerabilidade x ameaça x risco, tríade CIA (confidencialidade, integridade, disponibilidade), impacto/probabilidade/severidade, boas práticas gerais. |
| [`agent-snippets/persona-trecho.md`](./agent-snippets/persona-trecho.md) | Trecho que colei em `agent/persona.md` do meu clone do dio-agent, ativando o "modo especialista em segurança". |
| [`agent-snippets/agents-md-linha.md`](./agent-snippets/agents-md-linha.md) | Linha que acrescentei na tabela de skills do `AGENTS.md`, para o agente saber quando usar `vulnerability-analysis`. |
| [`lab-vulnerable-app/app.py`](./lab-vulnerable-app/app.py) | App Flask de laboratório com login vulnerável a SQL Injection (consulta montada por concatenação de string). |
| [`lab-vulnerable-app/app_corrigido.py`](./lab-vulnerable-app/app_corrigido.py) | Mesmo app, após a correção sugerida pelo agente (consulta parametrizada). |

> **Nota:** `agent-snippets/` existe só neste repositório de
> documentação, para deixar claro o que foi colado em cada arquivo
> original do `dio-agent`. No clone de trabalho, o conteúdo de
> `persona-trecho.md` foi colado dentro de `agent/persona.md`, e a
> linha de `agents-md-linha.md` foi incluída na tabela já existente do
> `AGENTS.md`.

---

## Como rodar o agente (harness Hermes)

1. Instale o Hermes seguindo a documentação indicada no README do
   [`dio-agent`](https://github.com/digitalinnovationone/dio-agent);
2. Clone o repositório base:
   ```bash
   git clone https://github.com/digitalinnovationone/dio-agent
   cd dio-agent
   ```
3. Copie os arquivos deste repositório para dentro do clone:
   - `skills/vulnerability-analysis/` → `dio-agent/skills/vulnerability-analysis/`
   - `agent/knowledge/security-basics.md` → `dio-agent/agent/knowledge/security-basics.md`
   - cole o conteúdo de `agent-snippets/persona-trecho.md` em `dio-agent/agent/persona.md`
   - cole a linha de `agent-snippets/agents-md-linha.md` na tabela de skills do `dio-agent/AGENTS.md`
4. **Importante:** abra o terminal **dentro da pasta do projeto**
   (`dio-agent/`) antes de rodar o Hermes — se ele for aberto em outro
   diretório, não encontra os arquivos do agente.
5. Rode o Hermes normalmente, como demonstrado nas aulas.

---

## Passo a passo do teste

1. **Código vulnerável:** criei `lab-vulnerable-app/app.py`, um login
   Flask que monta a consulta SQL por concatenação da entrada do
   usuário — SQL Injection clássico.
2. **Análise pelo agente:** pedi, como especialista em AppSec, para o
   agente encontrar a falha, explicar o princípio da exploração, citar
   a técnica correspondente do MITRE ATT&CK e propor a correção.
3. **Correção e validação:** troquei a consulta por uma consulta
   parametrizada (`app_corrigido.py`) e pedi uma nova varredura ao
   agente, que confirmou a mitigação do SQL Injection.
4. **Cenário de infraestrutura:** descrevi um servidor Ubuntu de
   laboratório exposto na internet e confirmei que o agente perguntou
   o contexto (quem tem acesso, há firewall, que serviços estão
   expostos) antes de sugerir qualquer comando de hardening.

---

## Melhoria escolhida

Entre as sugestões de evolução, escolhi **padronizar o formato de
saída da análise** (impacto, probabilidade e severidade sempre no
mesmo formato — ver a seção "Avaliação" dentro de
[`SKILL.md`](./skills/vulnerability-analysis/SKILL.md)). Isso permite
comparar diretamente casos diferentes (ex.: o SQL Injection do
`app.py` x um cenário de infraestrutura exposta), o que seria perdido
se cada análise usasse uma estrutura de texto livre diferente.

---

## Evidências

Capturas de tela da análise do `app.py`, das perguntas de contexto
feitas pelo agente e, para comparação, da mesma pergunta em um chat
genérico, estão na pasta [`/images`](./images).
