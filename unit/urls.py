from django.urls import path
from unit.views import LessonCreateView,LessonRetrieveUpdateDeleteView

urlpatterns=[
    path('module/<int:pk>/lesson/',LessonCreateView.as_view()),
    path('lesson/<int:pk>/',LessonRetrieveUpdateDeleteView.as_view()),
]