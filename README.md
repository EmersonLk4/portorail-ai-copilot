# portorail-ai-copilot

Plataforma de visibilidade e coordenação entre a **ferrovia e o porto** num corredor logístico, começando pelo
**Corredor de Nacala**. Acompanha a carga do comboio ao porto e mede atrasos, permanência e previsibilidade com dados
operacionais reais. Um assistente de IA em linguagem natural é uma camada opcional por cima dos mesmos dados.

> **Estado:** fase 0 (base técnica). Ainda não há painel, dados nem IA: a API tem `/health` e um `/api/chat` que só
> devolve a mensagem recebida. Decisões em [`docs/decisoes.md`](docs/decisoes.md); estratégia do piloto em
> [`docs/estrategia-piloto.md`](docs/estrategia-piloto.md).

## Estrutura

```
backend/    API FastAPI (Python 3.14)
frontend/   Aplicação web Next.js 16 + Tailwind CSS 4 (Node 26)
docs/       Decisões e estratégia
```

## Arrancar em desenvolvimento

**Backend**

```bash
cd backend
python -m venv .venv
.venv/Scripts/activate        # Windows; em Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env          # preencher; a IA está desligada por omissão (AI_PROVIDER=none)
uvicorn app.main:app --reload # http://localhost:8000 (documentação em /docs)
python -m pytest              # testes
```

**Frontend**

```bash
cd frontend
cp .env.example .env.local
npm ci
npm run dev                   # http://localhost:3000
npm run lint && npm run build
```

## Contribuir

- Ramos `feature/*`, `fix/*` e `chore/*` a partir de `main`, fundidos por pull request com o CI verde.
- Mensagens de commit em [Conventional Commits](https://www.conventionalcommits.org/).
- Nunca versionar segredos: as chaves ficam em `.env` (ignorado). Os ficheiros `.env.example` só têm valores fictícios.

## Licença

[MIT](LICENSE)
