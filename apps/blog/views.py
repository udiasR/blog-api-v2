from rest_framework.viewsets import ViewSet
from rest_framework.request import Request as DRFRequest
from rest_framework.response import Response as DRFResponse
from typing import Any

from apps.blog.models import Category, Tag
# Create your views here.


class CategoryViewSet(ViewSet):
    """ Return a list of categories """

    queryset = Category.objects

    def list(self,request: DRFRequest, *args: Any, **kwargs: Any):
        pass





class TagViewSet(ViewSet):
    """ Return a list of categories """

    queryset = Tag.objects

    def list(self,request: DRFRequest, *args: Any, **kwargs: Any):
        pass
    