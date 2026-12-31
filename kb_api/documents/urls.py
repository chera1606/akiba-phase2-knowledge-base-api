from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

app_name = "documents"

router = DefaultRouter()
router.register(r"documents", views.DocumentViewSet, basename="document")
router.register(r"categories", views.CategoryViewSet, basename="category")
router.register(r"tags", views.TagViewSet, basename="tag")

urlpatterns = [
    path("api/", include(router.urls)),
    path("documents/unoptimized/", views.document_list_unoptimized, name="unoptimized"),
    path("documents/optimized/", views.document_list_optimized, name="optimized"),
    path("documents/search/", views.document_search, name="search"),
]
