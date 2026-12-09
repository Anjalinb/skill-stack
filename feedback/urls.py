from django.urls import path
from feedback.views import ReviewCreateView,ReviewRetrieveUpdateDeleteView

urlpatterns=[
    path('course/<int:pk>/review/',ReviewCreateView.as_view()),
    path('review/<int:pk>/',ReviewRetrieveUpdateDeleteView.as_view()),
]