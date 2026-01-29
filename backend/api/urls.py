from django.urls import path
from .views import (
    CreateTokenAPIView,
    CancelTokenAPIView,
    NoShowAPIView,
    SlotStatusAPIView,
    DoctorView,
    DoctorDetailview,
)

urlpatterns = [
    path('doctor',DoctorView.as_view()),
    path('doctor/<int:pk>/',DoctorDetailview.as_view()),
    path('tokens/', CreateTokenAPIView.as_view()),
    path('tokens/cancel/', CancelTokenAPIView.as_view()),
    path('tokens/no-show/', NoShowAPIView.as_view()),
    path('slots/<int:slot_id>/status/', SlotStatusAPIView.as_view()),
]
