# Conhecimento de base: fundamentos de segurança da informação

> Este arquivo é consultado pela skill `vulnerability-analysis` para dar
> consistência conceitual às análises do agente.

## Vulnerabilidade, ameaça e risco

Esses três termos são frequentemente confundidos, mas significam
coisas diferentes:

- **Vulnerabilidade**: uma fraqueza em um sistema, processo ou pessoa
  que pode ser explorada (ex.: código que concatena entrada do usuário
  em uma consulta SQL).
- **Ameaça**: qualquer agente ou evento com potencial de explorar uma
  vulnerabilidade (ex.: um atacante externo, um funcionário mal
  intencionado, um erro humano).
- **Risco**: a combinação entre a probabilidade de uma ameaça explorar
  uma vulnerabilidade e o impacto que isso causaria. Em outras
  palavras: **Risco ≈ Vulnerabilidade × Ameaça × Impacto**.

Uma vulnerabilidade sem nenhuma ameaça plausível (ex.: um sistema
isolado, sem rede, sem usuários) representa um risco baixo, mesmo que a
falha técnica continue existindo. É por isso que o **contexto** muda
toda a análise.

## A tríade CIA (Confidencialidade, Integridade, Disponibilidade)

Toda vulnerabilidade pode ser entendida pelo tipo de propriedade que
ela compromete:

- **Confidencialidade**: garantir que a informação só seja acessada por
  quem tem permissão (ex.: um vazamento de senha compromete
  confidencialidade).
- **Integridade**: garantir que a informação não seja alterada de
  forma não autorizada (ex.: um atacante que modifica registros de um
  banco de dados compromete integridade).
- **Disponibilidade**: garantir que o sistema e a informação estejam
  acessíveis quando necessário (ex.: um ataque de negação de serviço
  compromete disponibilidade).

A maioria das vulnerabilidades compromete mais de um desses pilares.
Um SQL Injection bem-sucedido, por exemplo, pode comprometer os três:
ler dados sigilosos (confidencialidade), alterar registros
(integridade) e, em casos extremos, derrubar o banco de dados
(disponibilidade).

## Impacto, probabilidade e severidade

- **Impacto**: o tamanho do estrago caso a vulnerabilidade seja
  explorada. Considera: sensibilidade do dado envolvido, criticidade do
  sistema, quantidade de usuários afetados.
- **Probabilidade de exploração**: o quão fácil e provável é que a
  falha seja realmente explorada, dado o contexto (está exposta na
  internet? exige autenticação prévia? exige conhecimento técnico
  avançado?).
- **Severidade**: o resultado do cruzamento entre impacto e
  probabilidade. Uma falha de impacto crítico, mas com probabilidade
  muito baixa (ex.: exige acesso físico a um servidor trancado em uma
  sala segura), pode ter severidade menor do que uma falha de impacto
  médio, mas facilmente explorável por qualquer pessoa na internet.

## Classificações de referência

- **OWASP Top 10**: lista das categorias de risco mais críticas em
  aplicações web (ex.: A03:2021 — Injection, que inclui SQL
  Injection).
- **CWE (Common Weakness Enumeration)**: catálogo de tipos de falhas de
  software (ex.: CWE-89 para SQL Injection, CWE-79 para Cross-Site
  Scripting).
- **MITRE ATT&CK**: matriz de táticas e técnicas usadas por atacantes
  reais, organizadas por objetivo (ex.: acesso inicial, escalonamento
  de privilégio, exfiltração de dados). Útil para relacionar uma
  vulnerabilidade técnica ao comportamento real de um atacante.

## Boas práticas gerais (independente da falha específica)

- **Princípio do menor privilégio**: todo usuário, processo ou sistema
  deve ter apenas o acesso mínimo necessário para sua função.
- **Defesa em profundidade**: nunca confiar em uma única camada de
  proteção; combinar múltiplas barreiras (validação de entrada,
  autenticação, firewall, monitoramento).
- **Nunca confiar na entrada do usuário**: toda informação vinda de
  fora do sistema deve ser tratada como potencialmente maliciosa até
  prova em contrário.
- **Atualizações e patches**: grande parte das explorações reais usa
  vulnerabilidades já conhecidas e corrigidas — manter sistemas
  atualizados reduz drasticamente a superfície de ataque.
- **Monitoramento e resposta**: detectar rapidamente um incidente é tão
  importante quanto preveni-lo; logs e alertas bem configurados
  reduzem o tempo de exposição.
- **Autorização explícita antes de testar**: qualquer teste de
  segurança (mesmo educativo) só deve ser feito em sistemas próprios ou
  com autorização por escrito.
