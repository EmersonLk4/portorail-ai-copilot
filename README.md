# portorail-ai-copilot

Plataforma de visibilidade e coordenação entre a **ferrovia e o porto** num corredor logístico, começando pelo
**Corredor de Nacala**. Acompanha a carga do comboio ao porto e mede atrasos, permanência e previsibilidade com dados
operacionais reais. Um assistente de IA em linguagem natural é uma camada opcional por cima dos mesmos dados.

> **Estado:** fase 1 (fundações). Ainda não há painel, dados nem IA: a API tem `/health`, `/health/ready` (base de
> dados) e um `/api/chat` que só devolve a mensagem recebida. Decisões em [`docs/decisoes.md`](docs/decisoes.md); estratégia do piloto em
> [`docs/estrategia-piloto.md`](docs/estrategia-piloto.md).

## Estrutura

```
backend/              API FastAPI (Python 3.14), SQLAlchemy 2 e migrações Alembic
  app/core/           configuração (lida de backend/.env)
  app/db/             ligação à base de dados e base dos modelos
  migrations/         migrações da base de dados
frontend/             Aplicação web Next.js 16 + Tailwind CSS 4 (Node 26)
docs/                 Decisões e estratégia
docker-compose.yml    PostgreSQL + API + web, para desenvolvimento local
```

## Arrancar tudo com Docker

```bash
docker compose up --build     # web em http://localhost:3000, API em http://localhost:8000/docs
docker compose down           # parar (acrescentar -v para apagar a base de dados local)
```

A API aplica as migrações ao arrancar. A chave de IA, se existir, é lida de `backend/.env`.

## Arrancar em desenvolvimento

**Backend**

```bash
cd backend
python -m venv .venv
.venv/Scripts/activate        # Windows; em Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env          # preencher; a IA está desligada por omissão (AI_PROVIDER=none)
docker compose up -d db       # só o PostgreSQL
alembic upgrade head          # aplicar as migrações
uvicorn app.main:app --reload # http://localhost:8000 (documentação em /docs)
ruff check . && ruff format --check .
python -m pytest              # sem DATABASE_URL definido, o teste com PostgreSQL real é saltado
```

**Frontend**

```bash
cd frontend
cp .env.example .env.local
npm ci
npm run dev                   # http://localhost:3000
npm run lint && npm run typecheck && npm run build
```

## Contribuir

- Ramos `feature/*`, `fix/*` e `chore/*` a partir de `main`, fundidos por pull request com o CI verde.
- Mensagens de commit em [Conventional Commits](https://www.conventionalcommits.org/).
- O `main` exige pull request e os checks `test` (backend) e `build` (frontend). Modelo de PR em
  `.github/pull_request_template.md`.
- Nunca versionar segredos nem dados reais de parceiros: ver [SECURITY.md](SECURITY.md).

## Licença

[MIT](LICENSE)
