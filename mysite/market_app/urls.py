from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CartViewSet, CartitemViewSet

router = DefaultRouter()
router.register("cart", CartViewSet)
router.register("cartitem", CartitemViewSet)

urlpatterns = [
    path("", include(router.urls)),
]