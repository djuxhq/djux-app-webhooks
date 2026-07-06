from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import WebhookEndpointViewSet


router = DefaultRouter()
router.register("webhooks", WebhookEndpointViewSet, basename="webhooks")

urlpatterns = [
    path("", include(router.urls)),
]
