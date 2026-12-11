# Decisões do projecto

Registo das decisões de produto e de arquitectura. As decisões mais recentes prevalecem sobre as anteriores.

## D1 · Foco: a ligação ferroviária ao porto num corredor logístico (11/12/2026)

O MVP concentra-se na interface entre a ferrovia e o porto, integrada num corredor logístico, por ser a opção com
maior impacto estratégico e económico para Moçambique. Começa por **um corredor (Nacala)** e **um fluxo de
mercadorias** acordado com o parceiro.

## D2 · Parceiro-alvo: Corredor de Desenvolvimento do Norte (CDN) (11/12/2026)

A plataforma é desenvolvida para ser apresentada ao CDN como um piloto de baixo risco: um problema operacional
concreto, não uma plataforma genérica.

**A confirmar antes da abordagem:** as fontes indicam que a concessão do Porto de Nacala ao CDN terminou em 2020 e que
o porto voltou à gestão directa do CFM. O CDN fica ligado à operação ferroviária (Nacala Logistics). Os dados do lado
do porto podem ter de vir do **CFM**. Ver `docs/estrategia-piloto.md`.

## D3 · Independência do fornecedor de IA (11/12/2026)

Não é obrigatório ter um modelo local, mas a plataforma **não pode ficar dependente de um fornecedor de IA na nuvem**:

- os indicadores, o painel e os relatórios funcionam **sem IA**; a IA é uma camada opcional por cima;
- o acesso a modelos passa por uma interface própria (`LLMProvider`), com implementações trocáveis (Gemini, outro
  fornecedor na nuvem ou um modelo local) e uma implementação nula, usada nos testes e quando a IA está desligada;
- os números das respostas vêm sempre das mesmas funções de cálculo do painel, nunca do modelo;
- os prompts, as ferramentas e o conjunto de avaliação ficam no repositório, independentes do fornecedor;
- o fornecedor escolhe-se por configuração (`AI_PROVIDER`), sem alterar código.

## D4 · Dados mínimos e entrada por ficheiro (11/12/2026)

O piloto começa com um conjunto mínimo de dados e com importação de **Excel ou CSV semanal**. A integração por API fica
para depois. Campos mínimos: identificação da carga, origem e destino, chegada prevista, chegada real, entrada e saída
do porto, chegada e partida dos comboios, volume transportado.
