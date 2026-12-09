from django.urls import path
from enrollment.views import EnrollmentCreateView,EnrollmentRetrieveUpdateDeleteView

urlpatterns=[
    path('course/<int:pk>/',EnrollmentCreateView.as_view()),
    path('<int:pk>/',EnrollmentRetrieveUpdateDeleteView.as_view()),
]