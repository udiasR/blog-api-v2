from rest_framework.viewsets import ViewSet
from .models import *
from typing import Any

from rest_framework.request import Request as DRFRequest
from rest_framework.response import Response as DRFResponse
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.views import TokenRefreshView

from rest_framework.status import HTTP_201_CREATED

from apps.auths.serializers import CustomUserBaseSerializer, CustomUserRegisterSerializer, CustomUserLoginSerializer, CustomUserMeSerializer

class CustomUserViewSet(ViewSet):
    queryset = CustomUser.objects
    serializer_class = CustomUserBaseSerializer


    @action(
        methods=("POST",),
        detail=False,
        permission_classes=(AllowAny,),
    )
    def register(self, request: DRFRequest, *args: Any, **kwargs: Any):
        serializer: CustomUserRegisterSerializer = kwargs["serializer"]
        serializer.save()
        return DRFResponse(
            data=serializer.data,
            status=HTTP_201_CREATED,
        )


    @action(
        methods=("POST",),
        detail=False,
        permission_classes=(AllowAny,),
    )
    def login(self, request: DRFRequest, *args: Any, **kwargs: Any):
        pass



    @action(
        methods=("GET", "PATCH"),
        detail=False,
        permission_classes=(AllowAny,),
    )
    def me(self, request: DRFRequest, *args: Any, **kwargs: Any):
        user: CustomUser = kwargs["object"]
        if request.method == "PATCH":
            kwargs['serializer'].save()
        


class CustomTokenRefreshView(TokenRefreshView):
    def post(self, request: DRFRequest, *args: Any, **kwargs: Any):
        pass
#         response = super().post(request, *args, **kwargs)

#         access_token = response.data.pop("access")

#         response.headers["Authorization"] = f"Bearer {access_token}"

#         return response