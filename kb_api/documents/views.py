from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector
from django.db import connection
from django.shortcuts import render
from django.test.utils import CaptureQueriesContext
from rest_framework import viewsets

from .models import Category, Document, Tag
from .serializers import CategorySerializer, DocumentSerializer, TagSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    """CRUD API endpoint for knowledge base categories."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TagViewSet(viewsets.ModelViewSet):
    """CRUD API endpoint for document tags."""

    queryset = Tag.objects.all()
    serializer_class = TagSerializer


class DocumentViewSet(viewsets.ModelViewSet):
    """CRUD API endpoint for knowledge base documents."""

    queryset = Document.objects.select_related("author", "category").prefetch_related("tags")
    serializer_class = DocumentSerializer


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


def document_search(request):
    """Full-text search using PostgreSQL SearchVector, SearchQuery, and SearchRank."""
    query = request.GET.get("q", "").strip()
    rows = []
    query_count = 0

    if query:
        search_vector = SearchVector("title", "body", config="english")
        search_query = SearchQuery(query, config="english")

        with CaptureQueriesContext(connection) as queries:
            documents = list(
                Document.objects.select_related("author", "category")
                .prefetch_related("tags")
                .annotate(
                    search=search_vector,
                    rank=SearchRank(search_vector, search_query),
                )
                .filter(search=search_query)
                .order_by("-rank", "-created_at")[:50]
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
        query_count = len(queries)

    return render(
        request,
        "documents/document_list.html",
        {
            "mode": f"Full-Text Search: '{query}'" if query else "Full-Text Search",
            "is_optimized": True,
            "search_query": query,
            "query_count": query_count,
            "rows": rows,
        },
    )
