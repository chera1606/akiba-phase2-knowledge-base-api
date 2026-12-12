# Knowledge Base / Support Docs API

A relational database project for a Knowledge Base / Support
Documentation API, built using PostgreSQL, raw SQL, and Python.

This project is the first phase of a larger Django REST API
capstone project.

## 1. Project Overview

The Knowledge Base API provides a structured way to manage
technical documentation, users, categories, and tags.

The database supports:

- User management.
- Technical documentation storage.
- Document categorization.
- Document tagging.
- Analytical SQL queries.
- Database performance analysis.
- Python-to-PostgreSQL connectivity.

## 2. Technology Stack

- PostgreSQL
- Python 3.13
- Psycopg 3
- python-dotenv
- Raw SQL

## 3. Project Structure

```text
knowledge-base-api/
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   ├── queries.sql
│   └── indexes.sql
├── scripts/
│   └── connect_db.py
├── docs/
│   ├── erd.png
│   └── erd.mmd
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 4. Entity Relationship Diagram

The database contains five tables:

1. users
2. documents
3. categories
4. tags
5. document_tags

![Knowledge Base ERD](docs/erd.png)

### Database Relationships

- One user can create many documents.
- One category can contain many documents.
- One document can have many tags.
- One tag can belong to many documents.
- document_tags implements the many-to-many relationship.

## 5. Database Design and Normalization

The database follows Third Normal Form (3NF).

### First Normal Form (1NF)

Each column stores atomic values. Multiple tags are not
stored in a single document column.

### Second Normal Form (2NF)

The document_tags table uses a composite primary key
(document_id, tag_id). Its non-key attributes depend on
the complete key.

### Third Normal Form (3NF)

User, category, and tag information is stored separately.
Non-key attributes do not depend transitively on other
non-key attributes.

## 6. Installation and Setup

### Prerequisites

- Python 3.13 or compatible version.
- PostgreSQL 18 or compatible version.
- Git.

### Clone the repository

```bash
git clone https://github.com/chera1606/akiba-phase2-knowledge-base-api.git
cd akiba-phase2-knowledge-base-api
```

### Create a Python virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Copy .env.example to .env and configure:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=knowledge_base
DB_USER=postgres
DB_PASSWORD=your_password
```

Never commit the actual .env file.

## 7. Database Creation

Create the PostgreSQL database:

```sql
CREATE DATABASE knowledge_base;
```

Alternatively, execute the command using psql:

```bash
psql -U postgres -c "CREATE DATABASE knowledge_base;"
```

## 8. Create the Database Schema

Run:

```bash
psql -U postgres -d knowledge_base -f database/schema.sql
```

This creates all five database tables and their constraints.

## 9. Insert Sample Data

Run:

```bash
psql -U postgres -d knowledge_base -f database/seed.sql
```

The sample dataset includes at least:

- 5 users.
- 5 categories.
- 10 tags.
- 20 documents.
- Document-tag relationships.

## 10. Execute Analytical Queries

Run:

```bash
psql -U postgres -d knowledge_base -f database/queries.sql
```

The five queries analyze:

1. Documents created by each user.
2. Documents in each category.
3. Most frequently used tags.
4. Users who created more than three documents.
5. Average document content length by category.

## 11. Indexing and Performance Analysis

### Analyzed Query

```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT id, title
FROM documents
WHERE category_id = (
    SELECT id
    FROM categories
    WHERE slug = 'database-systems'
);
```

### Before Index

Paste the actual EXPLAIN output here.

### Index Added

```sql
CREATE INDEX IF NOT EXISTS idx_documents_category_id
ON documents(category_id);
```

### After Index

Paste the actual EXPLAIN output here.

### Performance Comparison

Explain:

- Which scan type PostgreSQL selected before indexing.
- Which scan type PostgreSQL selected after indexing.
- Changes in estimated cost and execution time.
- Whether the index changed the execution plan.
- Why the index is useful for the expected query workload.

Do not claim an improvement unless your measured results
support that conclusion.

## 12. Python and PostgreSQL Connection

The Python script uses Psycopg 3 to connect to PostgreSQL.

Run:

```bash
python scripts/connect_db.py
```

The script:

- Reads configuration from .env.
- Connects to PostgreSQL.
- Executes five analytical queries.
- Displays query results.
- Handles connection and query errors.
- Closes database resources.

## 13. Database Scripts

| File          | Purpose                       |
| ------------- | ----------------------------- |
| schema.sql    | Creates database tables       |
| seed.sql      | Inserts sample records        |
| queries.sql   | Contains analytical queries   |
| indexes.sql   | Creates database indexes      |
| connect_db.py | Connects Python to PostgreSQL |

## 14. Security

- Database credentials are stored in .env.
- .env is excluded through .gitignore.
- .env.example documents the required configuration.
- Sample password values are placeholders, not real credentials.

## 15. Future Development

This database is the foundation for the next capstone
phase, where it will be integrated with Django REST Framework.

Planned functionality includes:

- REST API endpoints.
- Document CRUD operations.
- User authentication.
- Category and tag management.
- API validation and testing.

## 16. Author

Akiba Phase 2 Capstone Project.

Knowledge Base / Support Docs API.
