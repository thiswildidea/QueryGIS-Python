# PostgreSQL 11 with PostGIS Extension Dockerfile

This Dockerfile creates a PostgreSQL 11 container with PostGIS 3 extension installed and configured, suitable for geospatial data processing in a production environment.

## Features

- Based on official PostgreSQL 11 Bookworm image
- Includes PostGIS 3 extension and its dependencies
- Pre-configured with geospatial settings
- Supports proxy settings during build
- Includes health check functionality
- Secure configuration with appropriate permissions

## Prerequisites

- Docker installed on your system
- Basic understanding of Docker commands

## Build Instructions

### Build the Docker image

```bash
# Build with default settings
docker build -t postgres-postgis:11 -f Dockerfile.postgres .

# Build with proxy settings (if needed)
docker build \
  --build-arg HTTP_PROXY=http://your-proxy:port \
  --build-arg HTTPS_PROXY=http://your-proxy:port \
  -t postgres-postgis:11 \
  -f Dockerfile.postgres .
```

## Run Instructions

### Run the container with default settings

```bash
docker run -d \
  --name postgres-postgis \
  -p 5432:5432 \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=postgres \
  -v postgres-data:/var/lib/postgresql/data \
  postgres-postgis:11
```

### Run the container with custom settings

```bash
docker run -d \
  --name postgres-postgis \
  -p 5432:5432 \
  -e POSTGRES_USER=myuser \
  -e POSTGRES_PASSWORD=mypassword \
  -e POSTGRES_DB=mydb \
  -v /path/to/host/data:/var/lib/postgresql/data \
  postgres-postgis:11
```

## Verify Installation

### Check if the container is running

```bash
docker ps
```

### Verify PostgreSQL connection

```bash
docker exec -it postgres-postgis psql -U postgres -d postgres -c "SELECT version();"
```

### Verify PostGIS extension installation

```bash
docker exec -it postgres-postgis psql -U postgres -d postgres -c "SELECT postgis_full_version();"
```

### Check if geospatial functions are available

```bash
docker exec -it postgres-postgis psql -U postgres -d postgres -c "SELECT ST_AsText(ST_MakePoint(1, 2));"
```

## Docker Compose Example

For use with the Sanic application, you can create a `docker-compose.yml` file:

```yaml
version: '3.8'

services:
  postgres:
    build:
      context: .
      dockerfile: Dockerfile.postgres
    container_name: postgres-postgis
    ports:
      - "5432:5432"
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: postgres
    volumes:
      - postgres-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD", "pg_isready", "-U", "postgres", "-d", "postgres"]
      interval: 30s
      timeout: 5s
      retries: 5

  sanic-app:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: sanic-app
    ports:
      - "8080:8080"
    depends_on:
      postgres:
        condition: service_healthy
    environment:
      DATABASE_URL: postgresql://postgres:postgres@postgres:5432/postgres

volumes:
  postgres-data:
```

## Environment Variables

| Variable | Default Value | Description |
|----------|---------------|-------------|
| POSTGRES_USER | postgres | PostgreSQL username |
| POSTGRES_PASSWORD | postgres | PostgreSQL password |
| POSTGRES_DB | postgres | Default database name |
| TZ | Asia/Shanghai | Timezone setting |

## Data Persistence

The Dockerfile configures a volume at `/var/lib/postgresql/data` to persist database data. This ensures that your data remains intact even if the container is stopped or removed.

## Security Considerations

- For production environments, always use strong passwords
- Consider restricting network access to the container
- Regularly update the base image and installed packages
- Monitor container logs for unusual activity

## Troubleshooting

### Check container logs

```bash
docker logs postgres-postgis
```

### Access the container shell

```bash
docker exec -it postgres-postgis bash
```

### Verify PostGIS extension in a specific database

```bash
docker exec -it postgres-postgis psql -U postgres -d your_database -c "SELECT PostGIS_Version();"
```