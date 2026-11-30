from rest_framework.permissions import BasePermission


class IsCustomOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method=="GET":
            return request.user.is_authenticated#customer or organizer
        return request.user.is_authenticated and request.user.roles=="customer"






    def has_object_permission(self, request, view, obj):
        if request.method=="GET":
            return obj.user==request.user or obj.event.organizer==request.user
        else:
            return obj.user==request.user