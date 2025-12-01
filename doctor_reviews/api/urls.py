from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r"doctors", DoctorViewSet, basename="doctors")
router.register(r"doctors/(?P<doctor_id>\d+)/reviews", ReviewViewSet, basename="doctor-reviews")

urlpatterns = [
    path("", include(router.urls)),
]