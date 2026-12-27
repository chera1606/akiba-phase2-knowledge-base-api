from django.db import connection
from django.shortcuts import render
from django.test.utils import CaptureQueriesContext

from .models import Document


def document_list_unoptimized(request):
    """Retrieve documents without query optimization (demonstrates N+1 problem)."""
    with CaptureQueriesContext(connection) as queries:
        documents = list(Document.objects.all()[:50])
        rows = [
            {
                "title": doc.title,
                "author": doc.author.username,
                "category": doc.category.name if doc.category else "Uncategorized",
                "tags": [tag.name for tag in doc.tags.all()],
                "is_published": doc.is_published,
                "views": doc.views,
            }
            for doc in documents
        ]

    return render(
        request,
        "documents/document_list.html",
        {
            "mode": "Unoptimized (N+1 Problem)",
            "is_optimized": False,
            "query_count": len(queries),
            "rows": rows,
        },
    )


def document_list_optimized(request):
    """Retrieve documents using select_related() and prefetch_related()."""
    with CaptureQueriesContext(connection) as queries:
        documents = list(
            Document.objects.select_related("author", "category")
            .prefetch_related("tags")
            .all()[:50]
        )
        rows = [
            {
                "title": doc.title,
                "author": doc.author.username,
                "category": doc.category.name if doc.category else "Uncategorized",
                "tags": [tag.name for tag in doc.tags.all()],
                "is_published": doc.is_published,
                "views": doc.views,
            }
            for doc in documents
        ]

    return render(
        request,
        "documents/document_list.html",
        {
            "mode": "Optimized (select_related + prefetch_related)",
            "is_optimized": True,
            "query_count": len(queries),
            "rows": rows,
        },
    )
