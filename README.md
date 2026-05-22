# 🛡️ DevVault — Code-Snippet & Dokumentations-Manager

Verwalte Code-Snippets, Notizen und Dokumentationen mit Volltextsuche und Syntax-Highlighting.

## Tech-Stack

| Schicht | Technologie |
|---------|-------------|
| Frontend | React 19, Vite 6, React Router |
| Backend | FastAPI, SQLAlchemy, Pydantic |
| Datenbank | PostgreSQL 16 |
| Suche | Elasticsearch 8 |
| Container | Docker + Docker Compose |

## Architektur

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   React     │────▶│   FastAPI   │────▶│  PostgreSQL │
│  (Port 5174)│     │  (Port 8001)│     │  (Port 5433)│
└─────────────┘     └──────┬──────┘     └─────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │Elasticsearch│
                    │  (Port 9200)│
                    └─────────────┘
```

## Schnellstart

```bash
# 1. Umgebungsvariablen kopieren
cp .env.example .env

# 2. Alles starten
docker compose up --build

# 3. Services erreichen
Frontend:  http://localhost:5174
Backend:   http://localhost:8001/docs
```

## Features (geplant)

- [ ] Code-Snippets mit Syntax-Highlighting
- [ ] Markdown-Notizen mit Live-Preview
- [ ] Volltextsuche über Elasticsearch
- [ ] Tags und Sammlungen
- [ ] Öffentliche/private Snippets
