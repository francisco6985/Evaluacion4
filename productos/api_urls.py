from django.urls import path

from .api_views import (
    ProductoAPIListCreateView,
    ProductoAPIDetailView,
)

urlpatterns = [
    path(
        "productos/",
        ProductoAPIListCreateView.as_view(),
        name="api-productos-list",
    ),
    path(
        "productos/<int:pk>/",
        ProductoAPIDetailView.as_view(),
        name="api-productos-detail",
    ),
]