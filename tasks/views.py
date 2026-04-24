from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
import django_filters
from django.db.models import Q

from tasks.models import Project, Task
from tasks.serializers import (
    ProjectListSerializer, ProjectDetailSerializer,
    TaskListSerializer, TaskDetailSerializer,
    TaskCreateUpdateSerializer, TaskStatusUpdateSerializer,
)
from tasks.permissions import IsProjectMember, IsProjectOwner


class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            Q(owner=self.request.user) | Q(members=self.request.user)
        ).distinct()

    def get_serializer_class(self):
        if self.action == 'list':
            return ProjectListSerializer
        return ProjectDetailSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.owner != request.user:
            return Response(
                {'detail': 'Only owner can delete project'},
                status=status.HTTP_403_FORBIDDEN
            )
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=['post'], permission_classes=[IsProjectOwner])
    def add_member(self, request, pk=None):
        project = self.get_object()
        user_id = request.data.get('user_id')
        if not user_id:
            return Response({'detail': 'user_id required'}, status=status.HTTP_400_BAD_REQUEST)
        from django.contrib.auth import get_user_model
        User = get_user_model()
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
        project.members.add(user)
        return Response({'detail': 'Member added'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['delete'], permission_classes=[IsProjectOwner])
    def remove_member(self, request, pk=None):
        project = self.get_object()
        user_id = request.parser_context.get('kwargs', {}).get('user_id')
        if not user_id:
            return Response({'detail': 'user_id required'}, status=status.HTTP_400_BAD_REQUEST)
        from django.contrib.auth import get_user_model
        User = get_user_model()
        try:
            user = User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return Response({'detail': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
        project.members.remove(user)
        return Response({'detail': 'Member removed'}, status=status.HTTP_200_OK)


class TaskFilterSet(django_filters.FilterSet):
    deadline_gte = django_filters.DateFilter(field_name='deadline', lookup_expr='gte')
    deadline_lte = django_filters.DateFilter(field_name='deadline', lookup_expr='lte')

    class Meta:
        model = Task
        fields = ['status', 'priority', 'assignee', 'project']


class ProjectTasksView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsProjectMember]
    filter_backends = [DjangoFilterBackend]
    filterset_class = TaskFilterSet

    def get_queryset(self):
        project_id = self.kwargs.get('project_id')
        if project_id:
            return Task.objects.filter(project_id=project_id).select_related(
                'author', 'assignee', 'project'
            )
        return Task.objects.none()

    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        if self.action in ['update', 'partial_update']:
            if self.request.data.get('status') or self.request.data.get('priority'):
                return TaskStatusUpdateSerializer
            task = self.get_object()
            if task.assignee == self.request.user or task.project.owner == self.request.user:
                return TaskDetailSerializer
            if task.author == self.request.user:
                return TaskDetailSerializer
            return TaskListSerializer
        if self.action == 'create':
            return TaskCreateUpdateSerializer
        return TaskDetailSerializer

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        project_id = self.kwargs.get('project_id')
        if project_id:
            try:
                project = Project.objects.get(pk=project_id)
                ctx['project'] = project
            except Project.DoesNotExist:
                pass
        return ctx

    def perform_create(self, serializer):
        project_id = self.kwargs.get('project_id')
        project = Project.objects.get(pk=project_id)
        serializer.save(project=project, author=self.request.user)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance.author != request.user and instance.project.owner != request.user:
            return Response(
                {'detail': 'Only author or project owner can delete task'},
                status=status.HTTP_403_FORBIDDEN
            )
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        task = self.get_object()
        if task.assignee != request.user and task.project.owner != request.user:
            return Response(
                {'detail': 'Only assignee or project owner can change status'},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer = TaskStatusUpdateSerializer(task, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(TaskDetailSerializer(task).data)


class ProjectTaskDetailView(ProjectTasksView):
    pass