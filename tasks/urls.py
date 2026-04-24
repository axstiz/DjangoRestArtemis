from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tasks.views import ProjectViewSet, ProjectTasksView

router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')

urlpatterns = [
    path('', include(router.urls)),
    path('projects/<int:project_id>/tasks/', ProjectTasksView.as_view({'get': 'list', 'post': 'create'}), name='project-tasks'),
    path('projects/<int:project_id>/tasks/<int:pk>/', ProjectTasksView.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}), name='project-task-detail'),
    path('projects/<int:project_id>/tasks/<int:pk>/update_status/', ProjectTasksView.as_view({'patch': 'update_status'}), name='task-update-status'),
]