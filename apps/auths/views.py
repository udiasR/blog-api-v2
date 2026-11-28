from rest_framework.viewsets import ViewSet
from .models import *
from typing import Any

from rest_framework.request import Request as DRFRequest
from rest_framework.response import Response as DRFResponse
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny

from apps.auths.serializers import CustomUserBaseSerializer

class CustomUserViewSet(ViewSet):
    queryset = CustomUser.objects
    serializer_class = CustomUserBaseSerializer


    @action(
        methods=("POST",),
        detail=False,
        permission_classes=(AllowAny,),
    )
    def register(self, request: DRFRequest, *args: Any, **kwargs: Any):
        pass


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
        pass
