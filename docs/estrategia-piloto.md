# Estratégia do piloto: Corredor de Nacala

Resumo da estratégia de parceria e das implicações para a plataforma. Mantido pela equipa; não é um compromisso de
nenhuma das entidades citadas.

## Entidades e papéis

| Entidade | Papel possível no piloto |
|---|---|
| CDN (Nacala Logistics) | Dados e operação ferroviária; parceiro operacional |
| CFM | Dados e operação do Porto de Nacala; possível patrocinador da interface portuária |
| Um grande expedidor | Cargas, volumes, necessidades e atrasos do lado do cliente |

A estrutura institucional deve ser confirmada antes da abordagem (ver D2 em `docs/decisoes.md`).

## Problema a apresentar

> Reduzir a falta de visibilidade e de coordenação entre a chegada dos comboios e a movimentação da carga no Porto de
> Nacala.

Apresentar um problema, não uma plataforma. Procurar quem reconhece o problema e pode defender o piloto internamente:
Direcção de Operações, responsável pelo porto, Sistemas de Informação ou Transformação Digital, Planeamento e Logística.

## Piloto de baixo risco (6 a 8 semanas)

- Um fluxo específico de mercadorias.
- Um conjunto limitado de dados históricos e operacionais, por ficheiro (Excel ou CSV).
- Um painel de acompanhamento.
- Um relatório de ineficiências e oportunidades.
- Uma avaliação dos resultados com a equipa operacional.
- Sem integração profunda com os sistemas existentes.

## Indicadores que o piloto tem de medir

| Indicador | Cálculo | Dados |
|---|---|---|
| Atraso | chegada real − chegada prevista | chegada prevista e real |
| Previsibilidade | % de chegadas dentro da tolerância acordada | chegada prevista e real |
| Permanência no porto | saída do porto − entrada no porto | entrada e saída do porto |
| Eficiência ferroviária | tempos entre chegada e partida dos comboios | chegada e partida dos comboios |
| Utilização da capacidade | volume transportado ÷ capacidade | volume; **a capacidade não está na lista mínima** e tem de ser pedida ou acordada |

## Acordo de dados: implicações para a plataforma

O acordo deve definir os dados, quem lhes acede, a finalidade exclusiva, a confidencialidade e a segurança, a
propriedade dos dados e dos resultados, o prazo de conservação e eliminação e as condições de expansão. A plataforma
tem de o suportar desde o início:

- controlo de acessos por papel e registo de auditoria de quem consultou o quê;
- dados de cada parceiro isolados;
- eliminação completa dos dados no fim do prazo, com prova (registo da eliminação);
- implantação possível na infraestrutura do parceiro (Docker), se os dados não puderem sair;
- dados enviados a um fornecedor de IA só com autorização e só os necessários (ver D3).
