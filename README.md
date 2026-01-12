# Conflict of Interest (COI) Experiment

A Python CLI application designed to explore and test database relationship modeling for tracking user employment history and potential conflicts of interest. This project serves as an experimental playground for working with modern Python data validation, ORM patterns, and CLI design.

## Overview

This project demonstrates:
- **Temporal relationship tracking**: Managing user employment relationships with date ranges
- **Data integrity patterns**: Using Pydantic and SQLModel for type-safe data validation
- **Query optimization**: Implementing efficient queries for date-range based relationship lookups
- **CLI design**: Building intuitive command-line interfaces with Typer

## Tech Stack

- **Python 3.13** - Latest Python runtime
- **SQLModel** - SQL databases in Python with type annotations (SQLAlchemy + Pydantic)
- **Pydantic v2** - Data validation and settings management
- **Typer** - Modern CLI framework with type hints
- **Poetry** - Dependency management and packaging
- **SQLite** - Lightweight relational database (default)

## What This Project Tests

### 1. Temporal Data Modeling
- Tracking employment relationships with start and end dates
- Querying overlapping relationships within date ranges
- Handling open-ended relationships (current employment)
- Implements [Slowly Changing Dimension (SCD) Type 2](https://en.wikipedia.org/wiki/Slowly_changing_dimension) pattern in the `RelationshipEntry` model to maintain historical records with temporal validity

### 2. Type Safety & Validation
- Using Pydantic models for runtime validation
- SQLModel for type-safe ORM operations

### 3. CLI Patterns
- Command structure for database initialization and querying
- User-friendly date input handling
- Pretty-printing complex relationship data

## Getting Started

### Installation

```bash
poetry install
```

### Environment Setup

Check your Poetry environment:
```bash
poetry env info
```

### Usage

#### Initialize Database
```bash
poetry run python cli.py init
```

#### Query Relationships
```bash
poetry run python cli.py relationships <user_email> <start_date> [end_date]
```

Example:
```bash
poetry run python cli.py relationships john.doe@example.com 2024-01-01
```
