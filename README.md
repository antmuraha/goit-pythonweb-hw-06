# # GoIT Full Stack Python course: Working with ORM and migrations

## Summary

This repository contains the code for the GOIT homework 06. The project uses PostgreSQL, SQLAlchemy models, Alembic for migrations and a small seeding script to populate initial data.

![Database schema](images/postgres.png)

## Prerequisites

-   Docker or Podman (to run Postgres in a container)
-   Python 3.12+

## Start PostgreSQL (Docker / Podman)

You can run PostgreSQL in a container. The example below uses Docker; `podman` works with the same arguments.

```bash
# Run a postgres container (first time)
docker run --name goit_6_postgres \
	-p 5432:5432 \
	-e POSTGRES_PASSWORD=mysecretpassword \
	-v goit_6_pgdata:/var/lib/postgresql/data \
	-d postgres:18-alpine

# Stop the container
docker stop goit_6_postgres

# Start the container
docker start goit_6_postgres

# Connect to the database inside the container (psql)
docker exec -ti goit_6_postgres psql -U postgres
```

Notes:

-   The DB user is `postgres` and the password above is `mysecretpassword`. Adjust as needed.
-   The data is stored in a named Docker volume `goit_6_pgdata` so your data persists between restarts.

## Create and activate a Python virtual environment

From the project root run:
This project primarily uses the `uv` helper to create and populate virtual environments.

Preferred (uv):

```bash
# Create venv and install dependencies
uv venv
uv install

# Activate environments
source ,venv/bin/activate
```

## Run Alembic migrations (step 1-2)

Create the first migration (if you need to generate it locally):

```bash
alembic revision --autogenerate -m "Initial migration"
```

Apply migrations to the database:

```bash
alembic upgrade head
```

Note: Alembic reads its configuration from `alembic.ini` and the `env.py` inside the `migrations/` folder. Make sure your DB URL is configured there or via environment variables the code expects.

## Seed the database (step 3)

Populate the database with the project's sample data:

```bash
python seeds/run.py
```

This runs the seeding scripts located in the `seeds/` folder.

## Run my_select (step 4)

```bash
python tasks/my_select.py
```

## Notes & Contributing

This repository is intended for educational use as part of the GoIT course. You're welcome to adapt the code, improve error handling, add tests, or extend the functionality (e.g., dry-run mode, logging, exclude patterns).

## License

Created for educational purposes as part of the GoIT course curriculum.
