# Segurança

## Reportar uma vulnerabilidade

Não abras uma issue pública. Usa **Security → Report a vulnerability** neste repositório, para um relatório privado.
Indica o que encontraste, como reproduzir e o impacto possível. A resposta inicial é dada em até 5 dias úteis.

## Dados de parceiros

A plataforma trata dados operacionais de terceiros ao abrigo de acordos de dados (ver `docs/estrategia-piloto.md`):

- dados reais de parceiros **nunca** entram no repositório, nas issues, nos testes ou nos exemplos; usa dados
  sintéticos;
- chaves e palavras-passe ficam em `.env` (ignorado pelo git) ou nos *secrets* do GitHub;
- dados só são enviados a um fornecedor de IA com autorização do parceiro, e só os necessários.
