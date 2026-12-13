from django.urls import path
from task_management.views import TaskCreateView,TaskRetrieveUpdateDeleteView

urlpatterns=[
    path('module/<int:pk>/task/',TaskCreateView.as_view()),
    path('task/<int:pk>/',TaskRetrieveUpdateDeleteView.as_view())
]