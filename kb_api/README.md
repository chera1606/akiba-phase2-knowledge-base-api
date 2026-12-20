# Knowledge Base / Support Docs API — Week 2 (Django & ORM)

Week 2 builds the Django + PostgreSQL foundation for the Knowledge Base API inside `kb_api/`, kept separate from Week 1's raw SQL files (`database/`, `docs/`, `scripts/`).

## Project Structure

```text
kb_api/
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── documents/
│   ├── management/commands/seed_data.py
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── templates/documents/document_list.html
├── static/
├── orm_practice.py
├── QUERY_OPTIMIZATION_REPORT.md
└── README.md
```

## Setup & Installation

1. **Activate the virtual environment** (from repository root):
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Create PostgreSQL database**:
   ```sql
   CREATE DATABASE kb_django;
   ```

4. **Configure environment variables** in `.env` at the repository root (see `.env.example`):
   ```env
   DJANGO_SECRET_KEY=your_secret_key
   DJANGO_DEBUG=True
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=kb_django
   DB_USER=postgres
   DB_PASSWORD=your_postgres_password
   ```

5. **Run migrations** (from `kb_api/`):
   ```powershell
   cd kb_api
   python manage.py makemigrations
   python manage.py sqlmigrate documents 0001
   python manage.py migrate
   python manage.py showmigrations
   ```

6. **Create a superuser**:
   ```powershell
   python manage.py createsuperuser
   ```

7. **Seed the database** (creates 5+ authors, 6 categories, 12 tags, 1,000 documents):
   ```powershell
   python manage.py seed_data
   ```

8. **Run ORM practice queries**:
   ```powershell
   python orm_practice.py
   ```

9. **Run the development server & inspect Django Debug Toolbar**:
   ```powershell
   python manage.py runserver
   ```
   - Unoptimized view (N+1 problem): `http://127.0.0.1:8000/documents/unoptimized/`
   - Optimized view (`select_related` + `prefetch_related`): `http://127.0.0.1:8000/documents/optimized/`
   - Django Admin: `http://127.0.0.1:8000/admin/`
