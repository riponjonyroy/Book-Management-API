from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .models import Book
from .serializers import BookSerializer
class BookViewSet(viewsets.ModelViewSet):
 queryset=Book.objects.all()
 serializer_class=BookSerializer
 permission_classes=[IsAuthenticatedOrReadOnly]
 filter_backends=[DjangoFilterBackend,SearchFilter,OrderingFilter]
 filterset_fields=['category','author']
 search_fields=['title','author']
 ordering_fields=['title','price','published_date']
