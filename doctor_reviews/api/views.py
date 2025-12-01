from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend

from reviews.models import Doctor, Review
from .serializers import (
    DoctorListSerializer, DoctorReadSerializer, DoctorWriteSerializer,
    ReviewSerializer
)
from .permissions import IsAdminOrReadOnly, IsAuthorOrReadOnly
from .pagination import CustomPagination
from .throttling import ReviewsScopedThrottle


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().order_by("last_name", "first_name")
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = CustomPagination

    filter_backends = (DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter)
    filterset_fields = ("first_name", "last_name", "specialty")
    search_fields = ("^first_name", "^last_name", "specialty")
    ordering_fields = ("first_name", "last_name", "created_at")
    ordering = ("last_name", "first_name")
    def get_serializer_class(self):
        if self.action == "list":
            return DoctorListSerializer
        if self.action == "retrieve":
            return DoctorReadSerializer
        return DoctorWriteSerializer

    @action(detail=False, url_path="recent-doctors")
    def recent_doctors(self, request):
        doctors = Doctor.objects.all().order_by("-created_at")[:5]
        ser = self.get_serializer(doctors, many=True)
        return Response(ser.data)


class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]
    pagination_class = CustomPagination
    throttle_classes = [ReviewsScopedThrottle]

    filter_backends = (DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter)
    filterset_fields = ("rating", "author__username")
    search_fields = ("author_name", "text")
    ordering_fields = ("created_at", "rating")
    ordering = ("-created_at",)

    def get_queryset(self):
        doctor_id = self.kwargs.get("doctor_id")
        qs = Review.objects.select_related("doctor", "author").order_by("-created_at")
        return qs.filter(doctor_id=doctor_id) if doctor_id else qs

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)