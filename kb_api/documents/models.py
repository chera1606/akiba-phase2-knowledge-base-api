from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.search import SearchVector
from django.db import models


class Category(models.Model):
    """Represents a documentation category."""

    name = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "categories"

    def __str__(self) -> str:
        return self.name


class Tag(models.Model):
    """Represents a keyword tag attached to documents."""

    name = models.CharField(max_length=50, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Document(models.Model):
    """Represents a knowledge base article or support document."""

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    body = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="documents",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="documents",
    )
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name="documents",
    )
    is_published = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)
    metadata = models.JSONField(default=dict, blank=True)
    keywords = ArrayField(
        models.CharField(max_length=50),
        default=list,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            GinIndex(
                SearchVector("title", "body", config="english"),
                name="doc_fts_gin_idx",
            ),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(views__gte=0),
                name="document_views_non_negative",
            ),
            models.UniqueConstraint(
                fields=["author", "title"],
                name="unique_author_document_title",
            ),
        ]

    def __str__(self) -> str:
        return self.title
