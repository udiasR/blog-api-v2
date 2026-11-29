from django.urls import include, path

from rest_framework.routers import DefaultRouter


from apps.auths.views import CustomUserViewSet, CustomTokenRefreshView



router = DefaultRouter(trailing_slash = False)
router.register(prefix="users", viewset=CustomUserViewSet, basename="customuser")

urlpatterns = [
    path("v1/", include(router.urls))
    path("v1/token/refresh", CustomTokenRefreshView.as_view())
]


