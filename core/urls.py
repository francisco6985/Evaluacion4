
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.conf import settings
from django.urls import include, path
from django.conf.urls.static import static
from .views import healthz

urlpatterns = [
    path("admin/", admin.site.urls),

    path("accounts/", include("allauth.urls")),

    path(
        "login/",
        LoginView.as_view(),
        name="login",
    ),

    path(
        "logout/",
        LogoutView.as_view(),
        name="logout",
    ),

    path("", include("productos.urls")),
    path("api/", include("productos.api_urls")),
    path("api-auth/", include("rest_framework.urls")),
    path("healthz/", healthz, name="healthz"),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT,
    )
