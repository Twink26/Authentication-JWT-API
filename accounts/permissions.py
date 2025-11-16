from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """
    Permission class to check if user is admin
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            (request.user.role == 'admin' or request.user.is_superuser)
        )


class IsUser(permissions.BasePermission):
    """
    Permission class to check if user is regular user
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == 'user'
        )


class IsAdminOrUser(permissions.BasePermission):
    """
    Permission class to check if user is admin or regular user
    """
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated
        )

