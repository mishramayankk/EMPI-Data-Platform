# Enterprise Master Patient Index (EMPI) Pipeline

## Overview
This project implements a simplified Enterprise Master Patient Index (EMPI)
using Apache Airflow, Docker, and PostgreSQL.

## Architecture
CSV → Staging → EMPI Matching → Master Patient Table

## Stack
- Apache Airflow
- Docker
- PostgreSQL
- Python
- Pandas
- SQLAlchemy

## Features
- Incremental EMPI generation
- Identity resolution
- Historical preservation
- Airflow orchestration
- Containerized execution

## Run

```bash
astro dev start