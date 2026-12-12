
"""
Connects Python to PostgreSQL and executes
the project's analytical SQL queries.
"""

import os
import sys
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# Locate the project root and load its .env file.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

# Analytical queries defined in database/queries.sql.
QUERIES = [
    (
        "Documents created by each user",
        """
        SELECT
            u.full_name,
            COUNT(d.id) AS total_documents
        FROM users u
        LEFT JOIN documents d
            ON u.id = d.author_id
        GROUP BY u.id, u.full_name
        ORDER BY total_documents DESC;
        """
    ),
    (
        "Documents in each category",
        """
        SELECT
            c.name AS category_name,
            COUNT(d.id) AS total_documents
        FROM categories c
        LEFT JOIN documents d
            ON c.id = d.category_id
        GROUP BY c.id, c.name
        ORDER BY total_documents DESC;
        """
    ),
    (
        "Most frequently used tags",
        """
        SELECT
            t.name AS tag_name,
            COUNT(dt.document_id) AS usage_count
        FROM tags t
        LEFT JOIN document_tags dt
            ON t.id = dt.tag_id
        GROUP BY t.id, t.name
        ORDER BY usage_count DESC, t.name;
        """
    ),
    (
        "Users with more than three documents",
        """
        SELECT
            u.full_name,
            COUNT(d.id) AS total_documents
        FROM users u
        INNER JOIN documents d
            ON u.id = d.author_id
        GROUP BY u.id, u.full_name
        HAVING COUNT(d.id) > 3
        ORDER BY total_documents DESC;
        """
    ),
    (
        "Average document content length by category",
        """
        SELECT
            c.name AS category_name,
            COUNT(d.id) AS total_documents,
            ROUND(AVG(CHAR_LENGTH(d.content)), 2)
                AS average_content_length
        FROM categories c
        INNER JOIN documents d
            ON c.id = d.category_id
        GROUP BY c.id, c.name
        ORDER BY average_content_length DESC;
        """
    ),
]

def get_database_config():
    """Read and validate database configuration."""

    required_variables = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise ValueError(
            "Missing environment variables: "
            + ", ".join(missing_variables)
        )

    try:
        port = int(os.getenv("DB_PORT"))
    except ValueError as exc:
        raise ValueError("DB_PORT must be an integer.") from exc

    return {
        "host": os.getenv("DB_HOST"),
        "port": port,
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "connect_timeout": 5,
    }

def display_results(title, cursor):
    """Display a query's column names and returned rows."""

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    headers = [column.name for column in cursor.description]

    print(" | ".join(headers))
    print("-" * 70)

    rows = cursor.fetchall()

    if not rows:
        print("No records found.")
        return

    for row in rows:
        print(" | ".join(str(value) for value in row))

def main():
    """Connect to PostgreSQL and execute analytical queries."""

    try:
        config = get_database_config()

        print("Connecting to PostgreSQL...")

        # The connection context closes the connection automatically.
        with psycopg.connect(**config) as connection:
            print("Successfully connected to PostgreSQL!")

            with connection.cursor() as cursor:

                for title, query in QUERIES:
                    cursor.execute(query)
                    display_results(title, cursor)

        print("\nAll analytical queries executed successfully.")

    except ValueError as error:
        print(f"Configuration error: {error}")
        return 1

    except psycopg.OperationalError as error:
        print(f"Database connection error: {error}")
        return 1

    except psycopg.Error as error:
        print(f"Database query error: {error}")
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())