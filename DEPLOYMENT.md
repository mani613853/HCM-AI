# Deployment Guide

## Local Development

```bash
# Using Docker Compose
docker-compose up -d

# Or manually
# Terminal 1 - Backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python -m uvicorn app.main:app --reload

# Terminal 2 - Frontend
cd frontend
npm install
npm run dev

# Terminal 3 - PostgreSQL
docker run -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:15
```

## Docker Deployment

### Build Images

```bash
# Build backend
docker build -t crm-backend:latest ./backend

# Build frontend
docker build -t crm-frontend:latest ./frontend
```

### Push to Registry

```bash
# Docker Hub
docker tag crm-backend:latest your-username/crm-backend:latest
docker push your-username/crm-backend:latest

docker tag crm-frontend:latest your-username/crm-frontend:latest
docker push your-username/crm-frontend:latest

# AWS ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin \
  <account-id>.dkr.ecr.us-east-1.amazonaws.com

docker tag crm-backend:latest \
  <account-id>.dkr.ecr.us-east-1.amazonaws.com/crm-backend:latest
docker push \
  <account-id>.dkr.ecr.us-east-1.amazonaws.com/crm-backend:latest
```

## AWS Deployment

### Using ECS

1. **Create ECR repositories**
   ```bash
   aws ecr create-repository --repository-name crm-backend
   aws ecr create-repository --repository-name crm-frontend
   ```

2. **Push images**
   ```bash
   docker push <account>.dkr.ecr.region.amazonaws.com/crm-backend:latest
   docker push <account>.dkr.ecr.region.amazonaws.com/crm-frontend:latest
   ```

3. **Create RDS PostgreSQL**
   - Engine: PostgreSQL 15
   - Storage: 20 GB
   - Multi-AZ: Yes for production

4. **Create ECS Cluster**
   - Launch type: FARGATE
   - VPC: Your VPC
   - Subnets: Private subnets
   - Security groups: Allow 8000, 5173

5. **Create Task Definitions**
   - Backend: 256 CPU, 512 MB memory
   - Frontend: 256 CPU, 512 MB memory

6. **Create Services**
   - Desired count: 2 (for high availability)
   - Load balancer: ALB
   - Health checks: Enable

### Using App Service (Azure)

1. **Create Container Registry**
   ```bash
   az acr create --resource-group mygroup --name myregistry --sku Basic
   ```

2. **Push images**
   ```bash
   az acr build --registry myregistry --image crm-backend:latest ./backend
   az acr build --registry myregistry --image crm-frontend:latest ./frontend
   ```

3. **Create App Service Plan**
   ```bash
   az appservice plan create --name crm-plan --resource-group mygroup --sku B1 --is-linux
   ```

4. **Create Web Apps**
   ```bash
   az webapp create --resource-group mygroup --plan crm-plan --name crm-backend
   az webapp create --resource-group mygroup --plan crm-plan --name crm-frontend
   ```

5. **Configure Container Settings**
   ```bash
   az webapp config container set \
     --resource-group mygroup \
     --name crm-backend \
     --docker-custom-image-name myregistry.azurecr.io/crm-backend:latest
   ```

### Using Cloud Run (GCP)

```bash
# Deploy backend
gcloud run deploy crm-backend \
  --image gcr.io/my-project/crm-backend:latest \
  --platform managed \
  --region us-central1 \
  --set-env-vars DATABASE_URL=postgresql://...,GROQ_API_KEY=...

# Deploy frontend
gcloud run deploy crm-frontend \
  --image gcr.io/my-project/crm-frontend:latest \
  --platform managed \
  --region us-central1
```

## Production Configuration

### Environment Variables

```env
# Backend
DATABASE_URL=postgresql://user:password@host:5432/crm_db
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.3-70b-versatile
GROQ_FALLBACK_MODEL=llama-3.3-70b-versatile
ENVIRONMENT=production
DEBUG=false
CORS_ORIGINS=https://yourdomain.com

# Frontend
VITE_API_URL=https://api.yourdomain.com
```

### PostgreSQL

- Enable SSL connections
- Set strong password
- Use connection pooling (PgBouncer)
- Regular backups
- Monitor query performance

### Monitoring & Logging

```bash
# Using CloudWatch (AWS)
docker run -e AWS_ACCESS_KEY_ID=... \
  -e AWS_SECRET_ACCESS_KEY=... \
  --log-driver awslogs \
  --log-opt awslogs-group=/ecs/crm-backend \
  crm-backend:latest

# Using Application Insights (Azure)
# Add to requirements.txt:
azure-monitor-opentelemetry-exporter
```

### Security Checklist

- [ ] HTTPS only (SSL/TLS)
- [ ] Environment variables for secrets
- [ ] Database encryption
- [ ] API rate limiting
- [ ] CORS properly configured
- [ ] Input validation & sanitization
- [ ] Regular security updates
- [ ] Backup strategy
- [ ] Load testing
- [ ] Monitoring & alerting

## CI/CD Pipeline

### GitHub Actions Example

```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Build backend
        run: docker build -t crm-backend:latest ./backend
      
      - name: Push to ECR
        env:
          AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
        run: |
          aws ecr get-login-password | docker login --username AWS --password-stdin ...
          docker tag crm-backend:latest ...
          docker push ...
      
      - name: Deploy to ECS
        env:
          AWS_ACCESS_KEY_ID: ${{ secrets.AWS_ACCESS_KEY_ID }}
          AWS_SECRET_ACCESS_KEY: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
        run: |
          aws ecs update-service --cluster crm --service backend --force-new-deployment
```

## Cost Optimization

- Use spot instances for non-critical services
- Auto-scaling based on CPU/memory
- Shared database for multiple environments
- CloudFront CDN for frontend assets
- Serverless options for intermittent workloads

## Troubleshooting Production Issues

**High latency:**
- Check database connection pooling
- Verify Groq API response times
- Check network connectivity

**High error rates:**
- Review application logs
- Check Groq API rate limits
- Verify database health

**Memory leaks:**
- Monitor container memory usage
- Review Python memory profiling
- Check for unclosed connections

---

For detailed production deployment guidance, refer to cloud provider documentation and security best practices.
