# Cupid Learn – Backend Microservices Guide (Reusable Template)

This document explains how the **Cupid Learn** backend is structured and how to run/extend it. It’s written so you can reuse the same architecture for your next project.

- Repo root: `Cupid-Learn-App/`
- Backend root: `Cupid-Learn-App/cupid-backend/`
- API Gateway base URL (local): `http://localhost:8080/api`

---

## 1) Architecture Overview

### High-level

- **API Gateway** is the single entry point for clients.
- Each **microservice** is a separate Spring Boot app (Java 21) with its own port.
- Each data-owning microservice uses its own **PostgreSQL database**.
- Services are wired together via the gateway routes (HTTP). There are no cross-service DB joins.

### Current services in this repo

| Service | Folder | Port | DB | Notes |
|---|---|---:|---|---|
| API Gateway | `api-gateway/` | 8080 | - | Spring Cloud Gateway routing `/api/{service}/**` |
| Auth Service | `auth-service/` | 8081 | `auth_db` | Login/Register, JWT, OTP email verification |
| User Profile Service | `user-profile-service/` | 8082 | `user_profile_db` | Profiles and user related data |
| Organization Seat Service | `organization-seat-service/` | 8083 | `organization_seat_db` | Seats/org management |
| Subscription Service | `subscription-service/` | 8084 | `subscription_db` | Plans/subscriptions |
| Content Service | `content-service/` | 8085 | `content_db` | Lessons/quizzes/questions |
| Learning Progress Service | `learning-progress-service/` | 8086 | `learning_progress_db` | Progress tracking |
| AI Orchestration Service | `ai-orchestration-service/` | 8087 | - | Talks to OpenAI; rate limiting config |
| Admin Service | `admin-service/` | 8088 | `auth_db` | Admin operations; shares auth DB currently |
| Speech AI Service | `speech-ai-service/` | 8090 | - | Uses Google credentials file mount |

---

## 2) API Gateway Routing (authoritative)

Gateway config file:
- `cupid-backend/api-gateway/src/main/resources/application.yml`

### Route pattern

- Public base URL: `http://localhost:8080/api`
- Gateway routes are mapped as:
  - `/api/auth/**` -> `auth-service` (StripPrefix=1)
  - `/api/content/**` -> `content-service` (StripPrefix=1)
  - `/api/profiles/**` -> `user-profile-service` (StripPrefix=1)
  - `/api/organizations/**` -> `organization-seat-service` (StripPrefix=1)
  - `/api/subscriptions/**` -> `subscription-service` (StripPrefix=1)
  - `/api/progress/**` -> `learning-progress-service` (StripPrefix=1)
  - `/api/ai/**` -> `ai-orchestration-service` (StripPrefix=1)
  - `/api/speech/**` -> `speech-ai-service` (StripPrefix=1)
  - `/api/admin/**` -> `admin-service` (StripPrefix=1)

### Health endpoints

Each service has a gateway health route that strips 2 segments:
- `http://localhost:8080/api/auth/health`
- `http://localhost:8080/api/content/health`
- `http://localhost:8080/api/profiles/health`
- `http://localhost:8080/api/organizations/health`
- `http://localhost:8080/api/subscriptions/health`
- `http://localhost:8080/api/progress/health`
- `http://localhost:8080/api/ai/health`
- `http://localhost:8080/api/speech/health`
- `http://localhost:8080/api/admin/health`

---

## 3) Authentication & JWT

### Where JWT is configured

- In each Spring service `application.yml` there is:
  - `jwt.secret`
  - `jwt.expiration`

### Client usage

- Clients call login on auth-service through gateway.
- Clients send access token on secured requests:

```
Authorization: Bearer <access_token>
```

### OTP endpoints (Auth service)

Auth OTP Controller mapping:
- `/auth/otp/request`
- `/auth/otp/verify`

Via gateway:
- `POST http://localhost:8080/api/auth/otp/request`
- `POST http://localhost:8080/api/auth/otp/verify`

---

## 4) Databases & Migrations

### PostgreSQL

In Docker Compose:
- Postgres container port `5432`
- Host mapped port `5433`

So from your host machine:
- `jdbc:postgresql://localhost:5433/<db_name>`

### DB creation

DBs are created by:
- `cupid-backend/postgres-init.sql`

Currently creates:
- `user_profile_db`
- `organization_seat_db`
- `subscription_db`
- `content_db`
- `learning_progress_db`

Additionally, `POSTGRES_DB` defaults to `auth_db` (in docker-compose), so `auth_db` exists too.

### Flyway

- Services like `auth-service` use Flyway migrations in:
  - `src/main/resources/db/migration/`

**Important rule**: don’t edit already-applied migrations in a shared environment; create a new versioned migration instead.

---

## 5) Environment Variables

There are two common setups:

### A) Docker Compose env file

Copy:
- `cupid-backend/.env.example` -> `cupid-backend/.env`

Key variables:

- Postgres
  - `POSTGRES_USER`
  - `POSTGRES_PASSWORD`
  - `POSTGRES_DB` (default `auth_db`)

- JWT
  - `JWT_SECRET` (default: `supersecretkey-supersecretkey-supersecretkey-32bytes+`)
  - `JWT_EXPIRATION_SECONDS` (default `3600`)

- Logging
  - `JPA_SHOW_SQL` (default false in compose)

- SMTP (OTP email)
  - `SMTP_HOST`
  - `SMTP_PORT`
  - `SMTP_USERNAME`
  - `SMTP_PASSWORD`
  - `SMTP_AUTH`
  - `SMTP_STARTTLS`
  - `APP_MAIL_FROM`

- AI Orchestration
  - `OPENAI_API_KEY`
  - `OPENAI_MODEL` (default in compose: `gpt-4o-mini`)
  - `AI_RATE_LIMIT_RPM` (gateway/service config dependent)

- Speech service
  - `GOOGLE_APPLICATION_CREDENTIALS` (path mounted into container)

---

## 6) How to Run (Docker Compose)

### Prerequisites

- Docker Desktop

### Start everything

Run from:
- `Cupid-Learn-App/cupid-backend/`

Command:

```
docker compose up --build
```

Gateway:
- `http://localhost:8080/api`

Stop:

```
docker compose down
```

Reset DB (destructive):

```
docker compose down -v
```

---

## 7) How to Run (Local Maven) + Postgres in Docker

### Start only Postgres

Run from `cupid-backend/`:

```
docker compose up -d postgres
```

### Run services (separate terminals)

Run from repo root `Cupid-Learn-App/`:

```
mvn -f cupid-backend/auth-service/pom.xml spring-boot:run
mvn -f cupid-backend/user-profile-service/pom.xml spring-boot:run
mvn -f cupid-backend/organization-seat-service/pom.xml spring-boot:run
mvn -f cupid-backend/subscription-service/pom.xml spring-boot:run
mvn -f cupid-backend/content-service/pom.xml spring-boot:run
mvn -f cupid-backend/learning-progress-service/pom.xml spring-boot:run
mvn -f cupid-backend/admin-service/pom.xml spring-boot:run
mvn -f cupid-backend/api-gateway/pom.xml spring-boot:run
```

AI service (optional) is often run in Docker:

```
docker compose up --build ai-orchestration-service
```

---

## 8) Project Conventions (what to copy into your next backend)

### Service layout

Each service follows the same pattern:

- `src/main/java/...`
  - `controller/` REST endpoints
  - `service/` business logic
  - `domain/` JPA entities
  - `repository/` Spring Data repositories
  - `dto/` request/response classes
  - `config/` security/JWT/etc.
- `src/main/resources/application.yml`
- `src/main/resources/db/migration/` (if using Flyway)
- `pom.xml`
- `Dockerfile`

### Ports (current mapping)

- 8080 gateway
- 8081 auth
- 8082 profiles
- 8083 org seats
- 8084 subscription
- 8085 content
- 8086 progress
- 8087 ai orchestration
- 8088 admin
- 8090 speech

### Consistent config keys

- `SPRING_DATASOURCE_URL`
- `SPRING_DATASOURCE_USERNAME`
- `SPRING_DATASOURCE_PASSWORD`
- `JWT_SECRET`
- `JWT_EXPIRATION_SECONDS`
- `JPA_SHOW_SQL`

---

## 9) How to Add a New Microservice (Checklist)

Use this as a step-by-step template for your next project.

### 1) Create a new Spring Boot service

- Java 21
- Spring Boot 3.x
- Dependencies (typical):
  - Spring Web
  - Spring Data JPA
  - PostgreSQL Driver
  - Validation
  - Actuator
  - Spring Security (if protected endpoints)
  - Flyway (recommended)

### 2) Decide service name, port, and DB

- Example:
  - service name: `gamification-service`
  - port: `8091`
  - db: `gamification_db`

Update `application.yml`:
- `server.port`
- datasource URL default points to `localhost:5433/<db>` for local dev
- JWT settings
- actuator health exposure

### 3) Add DB creation

Add DB to `cupid-backend/postgres-init.sql`:

```
CREATE DATABASE gamification_db;
```

### 4) Add Docker Compose service

In `cupid-backend/docker-compose.yml` add:
- build context
- environment datasource URL `jdbc:postgresql://postgres:5432/gamification_db`
- ports mapping `8091:8091`
- depends_on postgres health

### 5) Add Gateway route

In `api-gateway/src/main/resources/application.yml` add:

- `- id: gamification-service-health` for `/api/gamification/health` (StripPrefix=2)
- `- id: gamification-service` for `/api/gamification/**` (StripPrefix=1)

Also add `GAMIFICATION_SERVICE_URI` env var to gateway service in docker-compose.

### 6) Implement controllers + DTOs

- Keep routes consistent with the gateway prefix. Example internal controller base:
  - `@RequestMapping("/gamification")`

Then client uses:
- `/api/gamification/...` via gateway.

### 7) Testing / smoke checks

- Add actuator health endpoint
- Add Postman collection requests (optional)

---

## 10) Troubleshooting

### Port conflicts

If a port is already in use:
- stop the process using the port
- or change the host port mapping in `docker-compose.yml`

### Flyway checksum mismatch

If you edited an applied migration:
- prefer creating a new migration
- or (dev only) reset volumes:

```
docker compose down -v
```

### OTP email not delivered

- Verify SMTP env vars are set and correct
- Check `auth-service` logs
- If user is already verified, OTP may not be issued

---

## Appendix: Useful files

- Run commands and notes: `Commands.txt`
- Docker compose: `cupid-backend/docker-compose.yml`
- Gateway routes: `cupid-backend/api-gateway/src/main/resources/application.yml`
- Auth config: `cupid-backend/auth-service/src/main/resources/application.yml`
- Env template: `cupid-backend/.env.example`
