import random
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from documents.models import Category, Document, Tag

User = get_user_model()

CATEGORIES = [
    ("Getting Started", "Onboarding guides, installation, and quickstart tutorials."),
    ("Django & ORM", "Django models, migrations, QuerySets, and ORM optimization."),
    ("PostgreSQL", "Database schema design, indexing, and SQL tuning."),
    ("API Design", "RESTful endpoints, authentication, and error handling."),
    ("Deployment & DevOps", "Environment variables, Docker, CI/CD, and monitoring."),
    ("Troubleshooting", "Common errors, debugging tips, and FAQ."),
]

TAGS = [
    "django",
    "python",
    "postgresql",
    "orm",
    "migrations",
    "performance",
    "security",
    "rest-api",
    "debugging",
    "docker",
    "testing",
    "tutorial",
]

AUTHORS = [
    ("alice_dev", "alice@example.com"),
    ("bob_backend", "bob@example.com"),
    ("carol_dba", "carol@example.com"),
    ("dave_ops", "dave@example.com"),
    ("eve_docs", "eve@example.com"),
]

TOPICS = [
    "Django QuerySet Optimization",
    "PostgreSQL Indexing Strategies",
    "Configuring Environment Variables Safely",
    "Understanding Django Migrations",
    "Solving the N+1 Query Problem",
    "Building Clean REST Endpoints",
    "Django Admin Customization Guide",
    "Working with ManyToMany Relationships",
    "Using select_related and prefetch_related",
    "Database Connection Pooling in Production",
]


class Command(BaseCommand):
    help = "Seed the database with authors, categories, tags, and 1,000+ documents."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=1000,
            help="Number of documents to create (default: 1000).",
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Delete existing documents, categories, and tags before seeding.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        count = options["count"]

        if options["clear"]:
            Document.objects.all().delete()
            Category.objects.all().delete()
            Tag.objects.all().delete()
            self.stdout.write(self.style.WARNING("Cleared existing documents, categories, and tags."))

        authors = []
        for username, email in AUTHORS:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={"email": email},
            )
            if created:
                user.set_password("BootcampPass123!")
                user.save()
            authors.append(user)

        categories = []
        for name, description in CATEGORIES:
            cat, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": description},
            )
            categories.append(cat)

        tags = []
        for tag_name in TAGS:
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            tags.append(tag)

        existing_count = Document.objects.count()
        if existing_count >= count:
            self.stdout.write(
                self.style.SUCCESS(f"Database already has {existing_count} documents. Skipping creation.")
            )
            return

        to_create = count - existing_count
        docs_to_insert = []
        start_idx = existing_count + 1

        for i in range(start_idx, start_idx + to_create):
            topic = random.choice(TOPICS)
            title = f"{topic} #{i}"
            slug = slugify(title)
            author = random.choice(authors)
            category = random.choice(categories)
            is_published = random.choice([True, True, False])
            views = 0 if i % 10 == 0 else random.randint(1, 500)
            body = (
                f"Detailed documentation for {title}. "
                f"Covers {category.name} best practices, Django ORM usage, and PostgreSQL tips."
            )
            docs_to_insert.append(
                Document(
                    title=title,
                    slug=slug,
                    body=body,
                    author=author,
                    category=category,
                    is_published=is_published,
                    views=views,
                    metadata={"source": "seed_data", "version": "1.0", "reading_time_min": random.randint(2, 12)},
                    keywords=[category.name.lower(), "django", "knowledge-base"],
                )
            )

        created_docs = Document.objects.bulk_create(docs_to_insert, batch_size=500)

        # Assign 1 to 4 random tags to each newly created document via the through table.
        through_model = Document.tags.through
        tag_links = []
        for doc in created_docs:
            chosen_tags = random.sample(tags, k=random.randint(1, 4))
            for tag in chosen_tags:
                tag_links.append(through_model(document_id=doc.id, tag_id=tag.id))
        through_model.objects.bulk_create(tag_links, batch_size=1000, ignore_conflicts=True)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(authors)} authors, {len(categories)} categories, "
                f"{len(tags)} tags, and {len(created_docs)} new documents "
                f"(total: {Document.objects.count()})."
            )
        )
