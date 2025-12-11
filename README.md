# MasteryOS Master Backend

FastAPI backend template with masteryos-core integration.

## Setup

1. Clone repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Unix)
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.template` to `.env` and configure
6. Run: `python main.py`

## Structure

- `app/api/endpoints/` - API route handlers
- `app/models/` - Database models
- `app/services/` - Business logic
- `app/schemas/` - Pydantic schemas
- `app/middleware/` - Custom middleware

## Core Package

This template uses `masteryos-core` for shared infrastructure:
- Database connections
- LLM integration
- Authentication
- API utilities

## Development

Run dev server:
```bash
uvicorn main:app --reload
```

Run tests:
```bash
pytest
```
