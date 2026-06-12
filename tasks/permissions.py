from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    message = "You need admin privileges for this action."

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_admin())


class IsOwnerOrAdmin(BasePermission):
    message = "You don't have permission to access this task."

    def has_object_permission(self, request, view, obj):
        if request.user.is_admin():
            return True
        return obj.owner == request.user
