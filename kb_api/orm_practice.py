"""
Django ORM Practice Queries (Week 2 - Task 6).

Run from kb_api/:
    python orm_practice.py
"""

import os
import sys
from pathlib import Path

import django

# Ensure kb_api/ is on sys.path and configure Django settings.
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.db.models import Avg, Count, F, Q  # noqa: E402
from documents.models import Category, Document  # noqa: E402


def run_orm_practice() -> None:
    """Execute and print all basic and advanced ORM practice queries."""

    # 1. Retrieve all documents.
    all_docs = Document.objects.all()
    print(f"1. Total documents: {all_docs.count()}")

    # 2. Retrieve only published documents.
    published_docs = Document.objects.filter(is_published=True)
    print(f"2. Published documents: {published_docs.count()}")

    # 3. Retrieve unpublished documents.
    unpublished_docs = Document.objects.filter(is_published=False)
    print(f"3. Unpublished documents: {unpublished_docs.count()}")

    # 4. Find documents containing the word "Django" in their title.
    django_docs = Document.objects.filter(title__icontains="Django")
    print(f"4. Documents with 'Django' in title: {django_docs.count()}")

    # 5. Retrieve the latest 10 documents.
    latest_10 = Document.objects.order_by("-created_at")[:10]
    print("5. Latest 10 document titles:", [doc.title for doc in latest_10])

    # 6. Find documents with more than 100 views.
    popular_docs = Document.objects.filter(views__gt=100)
    print(f"6. Documents with > 100 views: {popular_docs.count()}")

    # 7. Retrieve documents belonging to a specific category.
    category_name = "Django & ORM"
    category_docs = Document.objects.filter(category__name=category_name)
    print(f"7. Documents in '{category_name}': {category_docs.count()}")

    # 8. Find documents with zero views.
    zero_view_docs = Document.objects.filter(views=0)
    print(f"8. Documents with 0 views: {zero_view_docs.count()}")

    # 9. Count all published documents.
    published_count = Document.objects.filter(is_published=True).count()
    print(f"9. Count of published documents: {published_count}")

    # 10. Retrieve categories containing more than 5 documents.
    busy_categories = Category.objects.annotate(doc_count=Count("documents")).filter(doc_count__gt=5)
    print(
        "10. Categories with > 5 documents:",
        [(c.name, c.doc_count) for c in busy_categories],
    )

    # --- Advanced ORM requirements ---

    # 11. Use Q objects to search titles OR document bodies.
    search_term = "PostgreSQL"
    search_results = Document.objects.filter(
        Q(title__icontains=search_term) | Q(body__icontains=search_term)
    )
    print(f"11. Documents matching '{search_term}' in title OR body: {search_results.count()}")

    # 12. Use F objects to increment document views safely.
    sample_doc = Document.objects.first()
    if sample_doc:
        views_before = sample_doc.views
        Document.objects.filter(pk=sample_doc.pk).update(views=F("views") + 1)
        sample_doc.refresh_from_db()
        print(
            f"12. Incremented views for '{sample_doc.title}' safely with F(): "
            f"{views_before} -> {sample_doc.views}"
        )

    # 13. Use aggregate() to calculate total documents and average views.
    stats = Document.objects.aggregate(
        total_documents=Count("id"),
        average_views=Avg("views"),
    )
    print(f"13. Aggregate stats: {stats}")

    # 14. Use annotate() to count documents in each category.
    annotated_categories = Category.objects.annotate(document_count=Count("documents")).order_by(
        "-document_count"
    )
    print(
        "14. Documents per category:",
        [(c.name, c.document_count) for c in annotated_categories],
    )


if __name__ == "__main__":
    run_orm_practice()
