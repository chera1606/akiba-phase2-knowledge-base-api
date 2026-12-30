from django.contrib.auth import get_user_model
from django.utils.text import slugify
from rest_framework import serializers

from .models import Category, Document, Tag

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category records."""

    class Meta:
        model = Category
        fields = ["id", "name", "description", "created_at"]
        read_only_fields = ["id", "created_at"]


class TagSerializer(serializers.ModelSerializer):
    """Serializer for Tag records."""

    class Meta:
        model = Tag
        fields = ["id", "name"]
        read_only_fields = ["id"]


class DocumentSerializer(serializers.ModelSerializer):
    """Serializer for Document records with relationship handling."""

    author = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    author_username = serializers.CharField(source="author.username", read_only=True)
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=False,
        allow_null=True,
    )
    category_name = serializers.CharField(
        source="category.name",
        read_only=True,
        default=None,
    )
    tags = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        required=False,
    )
    tag_names = serializers.SlugRelatedField(
        source="tags",
        many=True,
        read_only=True,
        slug_field="name",
    )
    slug = serializers.SlugField(max_length=200, required=False)

    class Meta:
        model = Document
        fields = [
            "id",
            "title",
            "slug",
            "body",
            "author",
            "author_username",
            "category",
            "category_name",
            "tags",
            "tag_names",
            "is_published",
            "views",
            "metadata",
            "keywords",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "views", "created_at", "updated_at"]

    def create(self, validated_data):
        """Create a document, generating a unique slug from title if omitted."""
        tags = validated_data.pop("tags", [])
        if not validated_data.get("slug"):
            base_slug = slugify(validated_data["title"])
            slug = base_slug
            counter = 1
            while Document.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            validated_data["slug"] = slug

        document = Document.objects.create(**validated_data)
        if tags:
            document.tags.set(tags)
        return document

    def update(self, instance, validated_data):
        """Update a document and its tag relationships."""
        tags = validated_data.pop("tags", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if tags is not None:
            instance.tags.set(tags)
        return instance
