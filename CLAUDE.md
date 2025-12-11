# MasteryOS Master Backend Template

**Type:** FastAPI Application Template  
**Purpose:** Cloneable backend template for rapid expert instance deployment  
**Dependencies:** masteryos-core package  
**Target Deployment Time**: 5-7 days per expert after initial 30-day setup  
**Status:** Active Development (Brad Himel validation phase)

## Quick Navigation

### 🎯 Start Here
- **Deploying new expert?** → [Expert Deployment Guide](#expert-deployment-guide)
- **Local development setup?** → [Development Setup](#development-setup)
- **Understanding architecture?** → [Architecture Overview](#architecture-overview)
- **Customizing for expert?** → [Customization Guide](#customization-guide)

### 📁 Key Directories
```
masteryos-master-backend/
├── app/
│   ├── api/                 # API routes and endpoints
│   │   ├── v1/              # API version 1
│   │   └── dependencies.py  # Shared dependencies
│   ├── core/                # Core configuration
│   │   ├── config.py        # Settings management
│   │   └── security.py      # Auth and security
│   ├── models/              # Database models (SQLAlchemy)
│   ├── schemas/             # Pydantic schemas (API contracts)
│   ├── services/            # Business logic layer
│   ├── db/                  # Database utilities
│   └── main.py              # FastAPI application entry
├── migrations/              # Alembic database migrations
├── tests/                   # Test suite
├── scripts/                 # Deployment and utility scripts
├── docker/                  # Docker configuration
├── .env.example             # Environment variables template
└── pyproject.toml           # Dependencies and config
```

### 🔥 Critical Files
- `app/main.py` - FastAPI app initialization and middleware
- `app/core/config.py` - Environment-based configuration
- `app/api/v1/router.py` - Main API router
- `docker-compose.yml` - Local development services
- `.env.example` - Required environment variables
- `scripts/deploy_expert.py` - Expert deployment automation

## Architecture Overview

### Template Purpose
This is the **master template** that gets cloned for each expert instance:
- **Brad Himel (Expert #1)** → `masteryos-brad-backend/`
- **Alan (Expert #2)** → `masteryos-alan-backend/`
- **Future Expert #3** → `masteryos-expert3-backend/`

### Design Philosophy
1. **Clone and Customize** - 90% reusable, 10% expert-specific
2. **Container-Per-Tenant** - Each expert runs isolated instance
3. **Shared Core Package** - Common functionality via `masteryos-core`
4. **Rapid Deployment** - 5-7 days from clone to production
5. **Independent Sale** - Each expert business can be sold separately ($500K-2M valuation)

### Tech Stack
- **Framework**: FastAPI 0.104+
- **Database**: PostgreSQL 15+ with SQLAlchemy 2.0
- **Auth**: JWT tokens with credential vault
- **API Docs**: Auto-generated OpenAPI (Swagger)
- **Background Tasks**: Celery + Redis
- **File Storage**: S3-compatible (MinIO local, AWS prod)
- **Monitoring**: Structured logging + health checks

### Multi-Tenant Strategy
Each expert instance:
- Runs in dedicated Docker container
- Has isolated database (or schema)
- Uses own credential vault
- Maintains independent API keys
- Can be deployed/scaled independently

## Development Setup

### Prerequisites
```bash
# Required
Python 3.11+
Docker Desktop
PostgreSQL 15+ (or use Docker)
Redis (or use Docker)

# Recommended
Poetry for dependency management
Git with SSH configured
VS Code with Python extensions
```

### Quick Start

1. **Clone Template**
```bash
# For new expert deployment
git clone https://github.com/yourusername/masteryos-master-backend.git masteryos-YOUR_EXPERT-backend
cd masteryos-YOUR_EXPERT-backend
```

2. **Setup Environment**
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your values
# Critical variables:
# - DATABASE_URL
# - SECRET_KEY
# - EXPERT_ID
# - EXPERT_NAME
```

3. **Install Dependencies**
```bash
# With Poetry (recommended)
poetry install

# Or with pip
pip install -r requirements.txt

# Install masteryos-core
pip install masteryos-core==0.1.0
```

4. **Start Services**
```bash
# Start PostgreSQL + Redis via Docker
docker-compose up -d postgres redis

# Run database migrations
alembic upgrade head

# Seed initial data (expert profile, etc)
python scripts/seed_data.py
```

5. **Run Development Server**
```bash
# With hot reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or with Poetry
poetry run uvicorn app.main:app --reload
```

6. **Verify Installation**
```bash
# Check API health
curl http://localhost:8000/health

# View API docs
open http://localhost:8000/docs

# Run tests
pytest
```

## Expert Deployment Guide

### Phase 1: Clone and Configure (Day 1)

```bash
# 1. Clone master template
git clone masteryos-master-backend.git masteryos-EXPERT-backend
cd masteryos-EXPERT-backend

# 2. Initialize new git repo
rm -rf .git
git init
git remote add origin git@github.com:yourorg/masteryos-EXPERT-backend.git

# 3. Configure expert identity
./scripts/deploy_expert.py --expert-id "brad-himel-001" \
                           --expert-name "Brad Himel" \
                           --domain "newsletter-growth"

# This script updates:
# - .env with expert-specific values
# - docker-compose.yml with expert container names
# - README.md with expert branding
# - Initial database seed data
```

### Phase 2: Expert-Specific Customization (Days 2-3)

**Customize API Endpoints**
```python
# app/api/v1/endpoints/expert_endpoints.py
from fastapi import APIRouter, Depends
from masteryos_core.models import ExpertProfile

router = APIRouter(prefix="/brad", tags=["Brad Himel"])

@router.post("/newsletter-analysis")
async def analyze_newsletter(
    newsletter_url: str,
    current_user: User = Depends(get_current_user)
):
    """Brad-specific: Analyze newsletter growth potential."""
    # Expert-specific business logic here
    pass

@router.get("/growth-score")
async def calculate_growth_score(
    subscriber_count: int,
    open_rate: float,
    current_user: User = Depends(get_current_user)
):
    """Brad-specific: Calculate newsletter growth score."""
    # Expert-specific algorithm
    pass
```

**Add Expert Data Models**
```python
# app/models/expert_models.py
from sqlalchemy import Column, Integer, String, Float, JSON
from app.db.base_class import Base

class NewsletterAnalysis(Base):
    """Brad-specific: Newsletter analysis results."""
    __tablename__ = "newsletter_analyses"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    newsletter_url = Column(String, nullable=False)
    subscriber_count = Column(Integer)
    growth_score = Column(Float)
    recommendations = Column(JSON)
    analyzed_at = Column(DateTime, default=datetime.utcnow)
```

**Configure Expert Settings**
```python
# app/core/expert_config.py
from masteryos_core.config import BaseExpertConfig

class BradHimelConfig(BaseExpertConfig):
    """Brad Himel specific configuration."""
    
    # Expert identity
    expert_id: str = "brad-himel-001"
    expert_name: str = "Brad Himel"
    domain: str = "newsletter-growth"
    
    # Business rules
    max_free_analyses: int = 3
    pro_subscriber_limit: int = 2500
    target_users_from_audience: int = 2500  # From 50K community
    
    # API integrations
    substack_api_key: str
    beehiiv_api_key: str
    convertkit_api_key: str
    
    class Config:
        env_prefix = "BRAD_"
```

### Phase 3: Integration & Testing (Days 4-5)

**Connect Expert MCP Server**
```python
# app/services/mcp_integration.py
from masteryos_core.mcp import MCPClient

class BradMCPService:
    """Integration with Brad's MCP server for AI operations."""
    
    def __init__(self):
        self.client = MCPClient(
            server_url=settings.brad_mcp_url,
            api_key=settings.brad_mcp_key
        )
    
    async def analyze_with_ai(self, newsletter_data: dict):
        """Use Brad's trained AI to analyze newsletter."""
        return await self.client.call_tool(
            "brad_newsletter_analysis",
            parameters=newsletter_data
        )
```

**Test Expert Endpoints**
```python
# tests/test_brad_endpoints.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_newsletter_analysis():
    """Test Brad's newsletter analysis endpoint."""
    response = client.post(
        "/api/v1/brad/newsletter-analysis",
        json={"newsletter_url": "https://example.substack.com"},
        headers={"Authorization": f"Bearer {test_token}"}
    )
    assert response.status_code == 200
    assert "growth_score" in response.json()

def test_growth_score_calculation():
    """Test Brad's growth score algorithm."""
    response = client.get(
        "/api/v1/brad/growth-score",
        params={"subscriber_count": 5000, "open_rate": 0.45}
    )
    assert response.status_code == 200
    score = response.json()["score"]
    assert 0 <= score <= 100
```

### Phase 4: Deployment (Days 6-7)

**Production Deployment**
```bash
# 1. Build production image
docker build -t masteryos-brad-backend:latest -f docker/Dockerfile.prod .

# 2. Push to registry
docker tag masteryos-brad-backend:latest registry.example.com/brad-backend:latest
docker push registry.example.com/brad-backend:latest

# 3. Deploy to AWS ECS/Kubernetes
kubectl apply -f k8s/brad-deployment.yml

# Or with Docker Compose on VM
docker-compose -f docker-compose.prod.yml up -d
```

**Post-Deployment Verification**
```bash
# Health check
curl https://brad-api.masteryos.com/health

# Test authenticated endpoint
curl -H "Authorization: Bearer $TOKEN" \
     https://brad-api.masteryos.com/api/v1/brad/growth-score?subscriber_count=1000&open_rate=0.40

# Check logs
docker logs masteryos-brad-backend --tail 100

# Monitor metrics
open https://grafana.masteryos.com/d/brad-dashboard
```

## Customization Guide

### What to Customize Per Expert

**ALWAYS Customize:**
- Expert identity in `.env` (EXPERT_ID, EXPERT_NAME, DOMAIN)
- Expert-specific endpoints in `app/api/v1/endpoints/expert_endpoints.py`
- Expert data models in `app/models/expert_models.py`
- Expert configuration in `app/core/expert_config.py`
- Business logic in `app/services/expert_service.py`
- Database seeds in `scripts/seed_data.py`

**RARELY Customize:**
- Core FastAPI setup in `app/main.py` (unless adding middleware)
- Authentication system in `app/core/security.py` (uses core package)
- Database connection in `app/db/session.py` (standardized)
- Health checks in `app/api/v1/endpoints/health.py`

**NEVER Customize:**
- Dependency on `masteryos-core` package
- Multi-tenant architecture patterns
- Logging and monitoring structure
- Docker base configuration

### Adding Expert-Specific Business Logic

Example: Brad's Newsletter Growth Calculator

```python
# app/services/brad_growth_service.py
from typing import Dict, Any
from datetime import datetime, timedelta
from masteryos_core.utils import validate_data
from app.models import NewsletterAnalysis
from app.core.expert_config import BradHimelConfig

class BradGrowthService:
    """Brad Himel's proprietary newsletter growth algorithms."""
    
    def __init__(self, config: BradHimelConfig):
        self.config = config
    
    def calculate_growth_score(
        self,
        subscriber_count: int,
        open_rate: float,
        click_rate: float,
        list_growth_rate: float
    ) -> Dict[str, Any]:
        """
        Calculate Brad's proprietary growth score (0-100).
        
        Algorithm based on Brad's 15+ years of newsletter expertise.
        """
        # Subscriber base score (0-30 points)
        subscriber_score = min(30, (subscriber_count / 10000) * 30)
        
        # Engagement score (0-40 points)
        engagement_score = (
            (open_rate * 25) +        # Open rate weight: 25 points
            (click_rate * 15)          # Click rate weight: 15 points
        )
        
        # Growth velocity score (0-30 points)
        growth_score = min(30, list_growth_rate * 100)
        
        total_score = subscriber_score + engagement_score + growth_score
        
        return {
            "overall_score": round(total_score, 1),
            "subscriber_score": round(subscriber_score, 1),
            "engagement_score": round(engagement_score, 1),
            "growth_score": round(growth_score, 1),
            "recommendation": self._get_recommendation(total_score),
            "calculated_at": datetime.utcnow().isoformat()
        }
    
    def _get_recommendation(self, score: float) -> str:
        """Generate recommendation based on score."""
        if score >= 80:
            return "Excellent! Ready for premium monetization strategies."
        elif score >= 60:
            return "Strong foundation. Focus on increasing engagement."
        elif score >= 40:
            return "Good potential. Optimize open rates and list growth."
        else:
            return "Early stage. Build consistent content and audience trust."
    
    async def analyze_newsletter(self, url: str) -> Dict[str, Any]:
        """
        Fetch and analyze newsletter from URL.
        
        Integrates with Substack/Beehiiv/ConvertKit APIs.
        """
        # Fetch newsletter data
        newsletter_data = await self._fetch_newsletter_data(url)
        
        # Calculate growth score
        score_data = self.calculate_growth_score(
            subscriber_count=newsletter_data["subscribers"],
            open_rate=newsletter_data["avg_open_rate"],
            click_rate=newsletter_data["avg_click_rate"],
            list_growth_rate=newsletter_data["monthly_growth_rate"]
        )
        
        # Store analysis
        analysis = NewsletterAnalysis(
            newsletter_url=url,
            **score_data
        )
        # Save to database
        
        return score_data
```

### Environment Variables Template

```bash
# .env.example - Copy to .env and customize

# Expert Identity (CUSTOMIZE FOR EACH EXPERT)
EXPERT_ID=brad-himel-001
EXPERT_NAME=Brad Himel
EXPERT_DOMAIN=newsletter-growth

# Application
APP_NAME=MasteryOS Brad Backend
ENVIRONMENT=development  # development | staging | production
DEBUG=true
SECRET_KEY=generate-strong-random-key-here
API_VERSION=v1

# Database (Each expert gets own database or schema)
DATABASE_URL=postgresql://brad_user:brad_pass@localhost:5432/masteryos_brad

# Redis (Can be shared or per-expert)
REDIS_URL=redis://localhost:6379/1

# Authentication
JWT_SECRET_KEY=another-strong-random-key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Expert-Specific API Keys (CUSTOMIZE)
BRAD_MCP_SERVER_URL=http://localhost:3000
BRAD_MCP_API_KEY=your-mcp-api-key
BRAD_SUBSTACK_API_KEY=your-substack-key
BRAD_BEEHIIV_API_KEY=your-beehiiv-key
BRAD_CONVERTKIT_API_KEY=your-convertkit-key

# AWS (For production)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_REGION=us-east-1
S3_BUCKET=masteryos-brad-assets

# Monitoring
SENTRY_DSN=
LOG_LEVEL=INFO

# Rate Limiting
RATE_LIMIT_PER_MINUTE=60
RATE_LIMIT_PER_HOUR=1000

# Feature Flags (Expert-specific)
ENABLE_FREE_TIER=true
MAX_FREE_ANALYSES=3
ENABLE_PRO_FEATURES=true
```

## API Structure

### Standard Endpoints (All Experts)

```python
# Health and system
GET  /health                    # Health check
GET  /metrics                   # Prometheus metrics
GET  /api/v1/                   # API info

# Authentication
POST /api/v1/auth/register      # User registration
POST /api/v1/auth/login         # User login
POST /api/v1/auth/refresh       # Refresh token
POST /api/v1/auth/logout        # Logout

# User management
GET  /api/v1/users/me           # Current user info
PUT  /api/v1/users/me           # Update profile
DELETE /api/v1/users/me         # Delete account
```

### Expert-Specific Endpoints (Customize)

```python
# Brad Himel Newsletter Growth Expert
POST /api/v1/brad/newsletter-analysis       # Analyze newsletter
GET  /api/v1/brad/growth-score              # Calculate growth score
GET  /api/v1/brad/recommendations           # Get recommendations
POST /api/v1/brad/track-metrics             # Track newsletter metrics
GET  /api/v1/brad/dashboard                 # Growth dashboard data
POST /api/v1/brad/ai-assistant              # Brad's AI assistant

# Alan Probiotic Gardener Expert (future)
POST /api/v1/alan/soil-analysis             # Analyze soil composition
GET  /api/v1/alan/garden-plan               # Generate garden plan
POST /api/v1/alan/probiotic-recipe          # Custom probiotic recipe
GET  /api/v1/alan/season-guide              # Seasonal gardening guide
```

## Database Migrations

### Creating New Migration

```bash
# Auto-generate migration from model changes
alembic revision --autogenerate -m "Add newsletter analysis table"

# Review generated migration in migrations/versions/
# Edit if needed, then apply:
alembic upgrade head
```

### Migration Best Practices

1. **Test migrations on dev database first**
2. **Always include rollback logic** (downgrade function)
3. **Never delete migrations** from version control
4. **Backup production database** before major migrations
5. **Run migrations in deployment pipeline** automatically

## Testing

### Test Structure
```bash
tests/
├── conftest.py                 # Shared fixtures
├── test_api/                   # API endpoint tests
│   ├── test_auth.py
│   ├── test_brad_endpoints.py
│   └── test_health.py
├── test_services/              # Business logic tests
│   └── test_brad_growth_service.py
├── test_models/                # Database model tests
└── test_integration/           # Integration tests
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_api/test_brad_endpoints.py

# Run only Brad-specific tests
pytest -k "brad"

# Run with verbose output
pytest -v

# Run integration tests (requires services running)
pytest tests/test_integration/ --run-integration
```

### Writing Expert Tests

```python
# tests/test_services/test_brad_growth_service.py
import pytest
from app.services.brad_growth_service import BradGrowthService
from app.core.expert_config import BradHimelConfig

@pytest.fixture
def brad_service():
    config = BradHimelConfig()
    return BradGrowthService(config)

def test_growth_score_calculation(brad_service):
    """Test Brad's growth score algorithm with known values."""
    result = brad_service.calculate_growth_score(
        subscriber_count=5000,
        open_rate=0.45,
        click_rate=0.08,
        list_growth_rate=0.05
    )
    
    assert "overall_score" in result
    assert 0 <= result["overall_score"] <= 100
    assert result["overall_score"] > 50  # Should be good score

def test_growth_score_components(brad_service):
    """Test individual score components."""
    result = brad_service.calculate_growth_score(
        subscriber_count=10000,
        open_rate=0.50,
        click_rate=0.10,
        list_growth_rate=0.08
    )
    
    # Verify component scores
    assert result["subscriber_score"] == 30  # Max subscribers
    assert result["engagement_score"] > 25  # Strong engagement
    assert result["growth_score"] > 20  # Good growth

@pytest.mark.asyncio
async def test_newsletter_analysis_integration(brad_service):
    """Test full newsletter analysis workflow."""
    # Mock external API calls
    with patch('app.services.brad_growth_service.fetch_newsletter_data') as mock_fetch:
        mock_fetch.return_value = {
            "subscribers": 5000,
            "avg_open_rate": 0.45,
            "avg_click_rate": 0.08,
            "monthly_growth_rate": 0.05
        }
        
        result = await brad_service.analyze_newsletter(
            "https://example.substack.com"
        )
        
        assert result["overall_score"] > 0
        assert "recommendation" in result
```

## Deployment

### Docker Configuration

```dockerfile
# docker/Dockerfile.prod
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app/ ./app/
COPY migrations/ ./migrations/
COPY scripts/ ./scripts/
COPY alembic.ini .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run migrations and start server
CMD alembic upgrade head && \
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Production Deployment Checklist

- [ ] Update `.env` with production values
- [ ] Set `DEBUG=false` and `ENVIRONMENT=production`
- [ ] Configure production database (RDS)
- [ ] Setup Redis (ElastiCache)
- [ ] Configure S3 bucket for file storage
- [ ] Setup SSL certificates
- [ ] Configure CDN (CloudFront)
- [ ] Setup monitoring (Sentry, Grafana)
- [ ] Configure log aggregation (CloudWatch)
- [ ] Test all expert-specific endpoints
- [ ] Run full test suite
- [ ] Backup database before deployment
- [ ] Deploy to staging environment first
- [ ] Smoke test staging deployment
- [ ] Deploy to production
- [ ] Verify production health checks
- [ ] Monitor error rates for 24 hours

## Monitoring & Logging

### Health Checks

```python
# app/api/v1/endpoints/health.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Comprehensive health check."""
    health_status = {
        "status": "healthy",
        "expert": settings.expert_name,
        "version": settings.api_version,
        "timestamp": datetime.utcnow().isoformat(),
        "checks": {}
    }
    
    # Database check
    try:
        db.execute("SELECT 1")
        health_status["checks"]["database"] = "healthy"
    except Exception as e:
        health_status["status"] = "unhealthy"
        health_status["checks"]["database"] = f"unhealthy: {str(e)}"
    
    # Redis check
    try:
        redis_client.ping()
        health_status["checks"]["redis"] = "healthy"
    except Exception as e:
        health_status["checks"]["redis"] = f"unhealthy: {str(e)}"
    
    return health_status
```

### Structured Logging

```python
# app/core/logging.py
import structlog
from app.core.config import settings

def setup_logging():
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer()
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )

# Usage in endpoints
logger = structlog.get_logger()

@router.post("/brad/newsletter-analysis")
async def analyze_newsletter(url: str):
    logger.info(
        "newsletter_analysis_started",
        expert_id=settings.expert_id,
        url=url
    )
    # ... analysis logic
    logger.info(
        "newsletter_analysis_completed",
        expert_id=settings.expert_id,
        url=url,
        score=result["overall_score"]
    )
```

## Common Issues & Solutions

### Database Connection Errors
```bash
# Problem: Can't connect to PostgreSQL
# Solution: Check if database is running
docker-compose ps
docker-compose up -d postgres

# Verify connection string in .env
# Format: postgresql://user:password@host:port/database
```

### Import Errors
```bash
# Problem: Cannot import masteryos_core
# Solution: Reinstall package
pip uninstall masteryos-core
pip install masteryos-core==0.1.0
```

### Migration Conflicts
```bash
# Problem: Alembic migration conflicts
# Solution: Reset migrations (dev only!)
# WARNING: This deletes all data
alembic downgrade base
rm migrations/versions/*.py
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### Docker Build Failures
```bash
# Problem: Docker image won't build
# Solution: Clear Docker cache
docker system prune -a
docker-compose build --no-cache
```

## Best Practices

### Expert Deployment
1. **Always start from master template** - Never fork from another expert
2. **Test locally first** - Verify all endpoints before deploying
3. **Use feature flags** - Gradual rollout of new expert features
4. **Monitor closely** - Watch logs/metrics for first 48 hours
5. **Document customizations** - Update this file with expert-specific details

### Code Quality
1. **Type hints everywhere** - Use Python type hints
2. **Pydantic for validation** - Never manual dict validation
3. **Keep endpoints thin** - Business logic in services layer
4. **Write tests first** - TDD for expert-specific features
5. **Log meaningful events** - Structured logging with context

### Security
1. **Never commit secrets** - Use .env and environment variables
2. **Rotate credentials regularly** - Especially API keys
3. **Rate limit all endpoints** - Prevent abuse
4. **Validate all inputs** - Use Pydantic schemas
5. **Keep dependencies updated** - Regular security patches

## Team Coordination

### Deployment Responsibilities
- **Jason** - Architecture decisions, infrastructure setup
- **Sumit** - Backend deployment, database management
- **Lee** - Frontend integration with backend APIs

### Communication
- **New expert deployment** - Team review of customization plan
- **Breaking changes** - Coordinate with frontend team
- **Database changes** - Migration review before production
- **API changes** - Update API documentation immediately

## Next Steps After Deployment

1. **Connect frontend** - Update API URLs in master frontend
2. **Test end-to-end** - Complete user workflows
3. **Enable monitoring** - Setup alerts and dashboards
4. **Document customizations** - Update expert-specific sections
5. **Plan next features** - Expert roadmap and enhancements

## Additional Resources

- **FastAPI Documentation**: https://fastapi.tiangolo.com
- **SQLAlchemy 2.0 Guide**: https://docs.sqlalchemy.org
- **Alembic Migrations**: https://alembic.sqlalchemy.org
- **Pydantic Validation**: https://docs.pydantic.dev
- **masteryos-core Package**: See core package documentation

---

**Last Updated**: 2024-12-11  
**Current Version**: 0.1.0 (Master Template)  
**Python Version**: 3.11+  
**License**: Proprietary (MasteryMade)  
**Current Expert Deployments**: Brad Himel (validation phase)
