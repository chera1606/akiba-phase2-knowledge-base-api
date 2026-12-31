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
    """Serializer for Document records with relationship handling and validation."""

    title = serializers.CharField(max_length=200, allow_blank=True)
    body = serializers.CharField(required=False, allow_blank=True, default="")
    author = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    author_username = serializers.CharField(source="author.username", read_only=True)
    category = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        required=False,
        allow_null=True,
        error_messages={
            "does_not_exist": "Selected category does not exist.",
            "incorrect_type": "Category must be a valid category ID.",
        },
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
        error_messages={
            "does_not_exist": "One or more selected tags do not exist.",
            "incorrect_type": "Tags must be valid tag IDs.",
        },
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

    def validate_title(self, value: str) -> str:
        """Ensure title is not empty and has at least 5 characters."""
        cleaned = value.strip()
        if not cleaned:
            raise serializers.ValidationError("Document title cannot be empty.")
        if len(cleaned) < 5:
            raise serializers.ValidationError(
                "Document title must be at least 5 characters long."
            )
        return cleaned

    def validate(self, attrs):
        """Require a non-empty body when publishing a document."""
        is_published = attrs.get(
            "is_published",
            getattr(self.instance, "is_published", False),
        )
        body = attrs.get(
            "body",
            getattr(self.instance, "body", ""),
        )
        if is_published and not (body or "").strip():
            raise serializers.ValidationError(
                {"body": "Document body is required when publishing."}
            )
        return attrs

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
