# MasteryOS Master Backend Template (FastAPI)

**Type:** FastAPI / Python Application Template  
**Purpose:** Cloneable backend template for rapid expert API deployment  
**Architecture:** RESTful API with PostgreSQL and vector search  
**Frontend Integration:** masteryos-master-frontend template  
**Target Deployment Time:** 5-7 days per expert (after initial 30-day setup)  
**Status:** Active Development (Brad Himel validation phase)

## Executive Summary

**Architecture:** FastAPI-based REST API with:
- ✅ PostgreSQL for relational data
- ✅ Pinecone for vector embeddings (expert knowledge)
- ✅ JWT authentication with role-based access
- ✅ Expert-specific API endpoints (clone and customize)
- ✅ Admin endpoints for user/subscription management

**Deployment Pattern:** Clone → Customize expert endpoints → Deploy

## Quick Start

### Prerequisites

```bash
# Required
Python 3.11+
PostgreSQL 15+
Pip or Poetry

# Recommended
pyenv (Python version management)
PostgreSQL GUI (pgAdmin, DBeaver)
```

### Setup

```bash
# Clone repository
git clone https://github.com/jdmac-msp/masteryos-master-backend.git
cd masteryos-master-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials

# Setup database
createdb masteryos
alembic upgrade head

# Run development server
uvicorn app.main:app --reload --port 8000
```

## Directory Structure

```
app/
├── api/
│   ├── v1/
│   │   ├── endpoints/
│   │   │   ├── auth.py           # Auth endpoints
│   │   │   ├── admin.py          # Admin endpoints
│   │   │   ├── users.py          # User management
│   │   │   ├── subscriptions.py  # Subscription logic
│   │   │   └── expert/           # Expert endpoints (CUSTOMIZE)
│   │   │       ├── brad.py       # Brad Himel endpoints
│   │   │       └── alan.py       # Alan endpoints (future)
│   │   └── api.py                # API router
│   └── deps.py                   # Dependencies (auth, db)
├── core/
│   ├── config.py                 # Configuration
│   ├── security.py               # JWT, password hashing
│   └── database.py               # Database connection
├── models/
│   ├── user.py                   # User model
│   ├── subscription.py           # Subscription model
│   └── expert/                   # Expert models (CUSTOMIZE)
│       ├── brad.py               # Brad-specific models
│       └── alan.py               # Alan-specific models
├── schemas/
│   ├── user.py                   # User schemas (Pydantic)
│   ├── auth.py                   # Auth schemas
│   └── expert/                   # Expert schemas (CUSTOMIZE)
│       └── brad.py               # Brad analysis schemas
├── crud/
│   ├── user.py                   # User CRUD operations
│   ├── subscription.py           # Subscription CRUD
│   └── expert/                   # Expert CRUD (CUSTOMIZE)
│       └── brad.py               # Brad analysis CRUD
├── services/
│   ├── email.py                  # Email service
│   ├── stripe.py                 # Stripe integration
│   └── expert/                   # Expert services (CUSTOMIZE)
│       ├── brad_analyzer.py      # Brad's newsletter analyzer
│       └── alan_analyzer.py      # Alan's garden analyzer
└── main.py                       # FastAPI app entry point
alembic/
├── versions/                     # Database migrations
└── env.py                        # Alembic config
tests/
└── api/
    └── v1/
        ├── test_auth.py
        └── test_expert.py
```

## Tech Stack

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Framework** | FastAPI | 0.104+ | REST API framework |
| **Language** | Python | 3.11+ | Primary language |
| **Database** | PostgreSQL | 15+ | Relational data |
| **Vector DB** | Pinecone | Latest | Expert knowledge embeddings |
| **ORM** | SQLAlchemy | 2.0+ | Database ORM |
| **Migrations** | Alembic | Latest | Database versioning |
| **Auth** | JWT | - | Token-based auth |
| **Validation** | Pydantic | 2.0+ | Data validation |
| **Testing** | Pytest | Latest | Unit/integration tests |
| **ASGI** | Uvicorn | Latest | ASGI server |

## API Structure

```
/api/v1/
├── /auth
│   ├── POST /login              # User login
│   ├── POST /signup             # User registration
│   ├── POST /logout             # User logout
│   ├── POST /refresh            # Refresh token
│   └── GET /me                  # Current user
├── /admin
│   ├── GET /users               # List all users
│   ├── GET /users/{id}          # Get user details
│   ├── PUT /users/{id}          # Update user
│   └── DELETE /users/{id}       # Delete user
├── /subscriptions
│   ├── POST /create-checkout    # Create Stripe checkout
│   ├── POST /webhook            # Stripe webhook
│   └── GET /status              # Check subscription
└── /expert
    └── /brad                    # Brad Himel endpoints
        ├── POST /analyze        # Analyze newsletter
        ├── GET /analyses/{id}   # Get analysis history
        └── GET /recommendations # Get recommendations
```

## Expert Deployment Guide (5-7 Days)

### Phase 1: Clone and Configure (Day 1)

```bash
# Clone master template
git clone masteryos-master-backend.git masteryos-brad-backend
cd masteryos-brad-backend

# Remove git history
rm -rf .git
git init

# Configure expert environment
cp .env.example .env
# Edit for Brad Himel

# Create dedicated database
createdb brad_himel
alembic upgrade head
```

### Phase 2: Implement Expert Logic (Days 2-4)

**Create Expert Endpoints** (`app/api/v1/endpoints/expert/brad.py`):
- Newsletter analysis endpoint
- Analysis history retrieval
- Recommendations generation

**Create Expert Models** (`app/models/expert/brad.py`):
- NewsletterAnalysis table
- Relationship with User model

**Create Expert Service** (`app/services/expert/brad_analyzer.py`):
- Newsletter scraping logic
- AI scoring with OpenAI
- Recommendation generation

**Create Expert CRUD** (`app/crud/expert/brad.py`):
- Create/read/update operations
- Analysis history queries
- Free tier limit checking

### Phase 3: Database Migrations (Days 5-6)

```bash
# Generate migration
alembic revision --autogenerate -m "Add Brad Himel newsletter analysis tables"

# Apply migration
alembic upgrade head

# Verify tables
psql brad_himel -c "\dt"
```

### Phase 4: Testing & Deployment (Day 7)

```bash
# Run tests
pytest

# Production deployment (Docker)
docker build -t masteryos-brad-backend .
docker push yourregistry/masteryos-brad-backend:latest

# Or deploy to cloud platform (Railway, Render, etc.)
```

## Environment Variables

```bash
# App Configuration
APP_NAME=MasteryOS Backend
ENV=development
DEBUG=True
API_V1_STR=/api/v1

# Database
DATABASE_URL=postgresql://postgres:password@localhost:5432/masteryos

# Security
SECRET_KEY=your-secret-key-here-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173

# Services
PINECONE_API_KEY=your-pinecone-api-key
OPENAI_API_KEY=sk-your-openai-key
STRIPE_API_KEY=sk_test_your-stripe-key
SENDGRID_API_KEY=SG.your-sendgrid-key

# Expert Configuration
EXPERT_ID=expert-001
EXPERT_NAME=Expert Name
```

## Authentication Flow

```
Frontend Login Request
    ↓
POST /api/v1/auth/login
    ↓
Verify email + password (bcrypt)
    ↓
Generate JWT token
    ↓
Set HTTP-only cookie: accessToken
    ↓
Return user data
    ↓
Frontend stores in UserContext
    ↓
Subsequent requests include cookie
    ↓
Middleware validates JWT
    ↓
Access granted/denied
```

## Database Schema

### Core Tables (Shared)

**users**
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    role VARCHAR(50) DEFAULT 'user',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

**subscriptions**
```sql
CREATE TABLE subscriptions (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    stripe_customer_id VARCHAR(255),
    plan_type VARCHAR(50),
    status VARCHAR(50),
    current_period_end TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Expert Tables (Brad Example)

**newsletter_analyses**
```sql
CREATE TABLE newsletter_analyses (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    url VARCHAR(500) NOT NULL,
    platform VARCHAR(50),
    overall_score FLOAT,
    subscriber_score FLOAT,
    engagement_score FLOAT,
    growth_score FLOAT,
    recommendations JSONB,
    detailed_insights JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_newsletter_analyses_user_id ON newsletter_analyses(user_id);
CREATE INDEX idx_newsletter_analyses_created_at ON newsletter_analyses(created_at);
```

## Testing

```bash
# All tests
pytest

# With coverage
pytest --cov=app tests/

# Specific test file
pytest tests/api/v1/test_brad.py -v

# Integration tests only
pytest -m integration
```

## Deployment

### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD alembic upgrade head && \
    uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Production Checklist

- [ ] Environment variables configured
- [ ] Database migrations run
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Error tracking (Sentry)
- [ ] Logging configured
- [ ] Health check endpoint working
- [ ] API documentation accessible

## Architecture Documentation

See `masteryos-master-backend-FASTAPI.md` for complete architecture documentation including:
- Detailed tech stack
- Authentication implementation
- Expert endpoint patterns
- Database schema details
- API documentation
- Best practices

## Support

- **Documentation:** See architecture docs
- **Issues:** GitHub Issues
- **Contact:** jason@masterymade.com

---

**Last Updated:** 2024-12-12  
**Version:** 1.0.0 (Master Template - FastAPI)  
**Python Version:** 3.11+  
**License:** Proprietary (MasteryMade)  
**Current Deployments:** Brad Himel (validation phase)
