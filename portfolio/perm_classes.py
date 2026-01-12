

from rest_framework import permissions 

class IsOwnerOrReadonly(permissions.BasePermission):
    def has_permisson(self, request, view):
        if request.method in permissions.SAFE_METHODs:
            return True
        if view.action in ['create','update',' destroy', 'partial_update']:
            return request.user and request.user.is_authenticated
        return True
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user