from rest_framework.permissions import BasePermission

class ClientPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.user_status == 'client':
            return True
        return False

class OwnerPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'owner'
