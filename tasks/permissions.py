from rest_framework import permissions


class IsProjectOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user


class IsProjectMember(permissions.BasePermission):
    def has_permission(self, request, view):
        project_id = view.kwargs.get('project_id')
        if project_id:
            from tasks.models import Project
            try:
                project = Project.objects.get(pk=project_id)
                return project.is_member(request.user)
            except Project.DoesNotExist:
                return False
        return True

    def has_object_permission(self, request, view, obj):
        return obj.project.is_member(request.user)


class CanManageProject(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user


class CanManageTask(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.author == request.user:
            return True
        if obj.assignee == request.user:
            return True
        return obj.project.owner == request.user


class CanEditTaskDescription(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return obj.project.is_member(request.user)
        if request.method in ['PUT', 'PATCH']:
            return obj.author == request.user or obj.project.owner == request.user
        return False


class CanDeleteTask(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method == 'DELETE':
            return obj.author == request.user or obj.project.owner == request.user
        return True