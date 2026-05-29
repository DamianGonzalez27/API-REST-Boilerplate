# Kerverus - Plataforma de Automatización y Despliegue de Infraestructura

**Kerverus** es una plataforma de automatización y monitoreo de despliegues en AWS. Gestiona la infraestructura como código mediante CloudFormation y permite a los operadores realizar despliegues controlados en múltiples entornos y cuentas de AWS.

## Descripción

Kerverus centraliza y estandariza el proceso de despliegue de aplicaciones en la nube de AWS. Diseñado para equipos de DevOps, permite:

- Desplegar infraestructura de forma segura y repetible
- Gestionar múltiples entornos (dev, develop, uat, staging, prd, sandbox)
- Administrar aplicaciones y sus variables de entorno
- Controlar versiones de despliegues
- Trabajar con múltiples cuentas y regiones de AWS

## Uso

### Requisitos Previos

1. Python 3.13+
2. AWS CLI configurado con los perfiles necesarios
3. Poetry (gestor de dependencias)

### Instalación

```bash
# Clonar el repositorio
git clone <repo-url>
cd kerverus-server

# Instalar dependencias
poetry install

# Configurar variables de entorno
cp .env.example .env
# Editar .env con las credenciales correspondientes
```

### Ejecutar el Servidor

```bash
poetry run server
```

El servidor se ejecutará en `http://localhost:5000`

### Comandos CLI Disponibles

```bash
# Desplegar un stack individual
poetry run deploy

# Desplegar stacks completos
poetry run deploy_all

# Consultar issues de Jira
poetry run jira

# Generar reporte de ECR
poetry run ecr

# Limpiar pool de Cognito
poetry run clean_pool

# Limpiar tabla de DynamoDB
poetry run clean_dynamo

# Listar infraestructura
poetry run list_infra
```

### Migraciones de Base de Datos

```bash
# Crear nueva migración
poetry run alembic revision --autogenerate -m "descripcion"

# Aplicar migraciones
poetry run alembic upgrade head
```

### Ejecutar Tests

```bash
poetry run pytest
poetry run pytest --cov=src
```

## Características Técnicas

### Arquitectura

El proyecto sigue una **arquitectura hexagonal** (Puertos y Adaptadores):

```
src/
├── adapters/          # Implementaciones de adaptadores
├── ports/              # Contratos/interfaces de puertos
├── modules/            # Lógica de dominio
│   └── clients/        # Módulo de clientes
│       ├── models/    # Modelos de datos (DB, HTTP, AWS)
│       └── repositories/  # Repositorios de datos
├── controllers/       # Controladores HTTP
├── scripts/           # Scripts CLI
└── containers.py      # Contenedor de dependencias
```

### Stack Tecnológico

| Componente | Tecnología |
|-----------|-------------|
| API | Flask 3.x |
| Base de datos | PostgreSQL + SQLAlchemy 2.x |
| ORM | SQLAlchemy (patrón Repository) |
| Validación | Pydantic 2.x |
| AWS SDK | boto3 |
| Contenedor DI | dependency-injector |
| Migraciones | Alembic |
| Servidor WSGI | Gunicorn |
| Docker | Python 3.13-slim |

### Capacidades

- **Multi-cuenta AWS**: Gestión de credenciales por perfil
- **Multi-región**: Soporte para mx-central-1, us-east-1
- **Infraestructura como Código**: CloudFormation templates
- **Tipos de componentes**: containers, fronts, lambdas, workers, api-privada, api-public, apps, base, events
- **Gestión de variables de entorno**: Por aplicación y entorno
- **Historial de despliegues**: Tracking completo de deployments
- **Integración con Jira**: Consulta y gestión de issues
- **Elasticsearch**: Búsqueda de logs y eventos
- **MongoDB**: Almacenamiento de documentos
- **Docker**: Despliegue containerizado con Gunicorn

### API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|------------|
| POST | `/v0/deploys` | Crear despliegue |
| POST | `/v1/deploys` | Crear despliegue (v1) |
| POST | `/v0/clients` | Gestionar clientes |
| POST | `/v0/repos` | Gestionar repositorios |
| POST | `/v0/accounts` | Gestionar cuentas AWS |
| POST | `/v0/applications` | Gestionar aplicaciones |

## Áreas de Oportunidad

### 1. Testing

- Coverage actual mínimo (solo 1 test)
- Falta testing unitario de servicios
- No hay tests de integración
- No hay tests E2E

### 2. Documentación API

- Sin especificación OpenAPI/Swagger
- No hay API docs interactivas
- Falta validación de esquemas

### 3. Seguridad

- Sin autenticación robusta en endpoints
- Sin rate limiting
- Sin RBAC (control de acceso basado en roles)
- Credenciales en variables de entorno (idealmente usar AWS Secrets Manager)

### 4. Observabilidad

- Sin integración con sistema de monitoreo (Datadog, CloudWatch)
- Sin alerting configurado
- Sin tracing distribuido
- Sin logs centralizados

### 5. Pipeline CI/CD

- Sin GitHub Actions / GitLab CI
- Sin lint automatizado
- Sin type checking automatizado
- Sin análisis estático de código

### 6. Automation

- Sin rollback automático ante fallos
- Sin pre-deployment checks
- Sin post-deployment validations
- Sin soporte para despliegues canary/blue-green

### 7. Orquestación

- Sin jobs asíncronos (message queue)
- Sin scheduler para tareas recurrentes
- Sin workflow engine

### 8. Infraestructura

- Sin soporte para Kubernetes
- Sin soporte para Terraform
- Sin gestión de estado Terraform
- Sin remote state en S3

### 9. Caching

- Sin capa de caché (Redis)
- Sin caché de respuestas API
- Sin invalidación de caché

### 10. Escalabilidad

- Sin auto-scaling configurado
- Sin load balancing
- Sin CDN integration