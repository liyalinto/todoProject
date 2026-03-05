from django.urls import path
from .views import TaskListAPIView,TaskCreateAPIView,TaskRetrieveAPIView,TaskUpdateAPIView,TaskDeleteAPIView
urlpatterns = [
    path("task/",TaskListAPIView.as_view() ),
    path("task/create",TaskCreateAPIView.as_view() ),
    path("task/<int:pk>/retrieve",TaskRetrieveAPIView.as_view() ),
    path("task/<int:pk>/update",TaskUpdateAPIView.as_view() ),
    path("task/<int:pk>/delete",TaskDeleteAPIView.as_view() ),
    






]