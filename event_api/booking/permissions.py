from rest_framework.permissions import BasePermission

class IsCustomerOrReadOnly(BasePermission):
    def has_permission(self, request, view):    #only for entering
        if request.method=="GET":   #customer or organizer can view the list
            return request.user.is_authenticated    #customer or organizer
        # only customer can create/update/delete
        return request.user.is_authenticated and request.user.role=='customer'

    # def has_object_permission(self, request, view, obj):    #for entering and make changes(create,update,delete)
    #     if request.method=="GET":
    #         # customer of booking or event organizer of the booking
    #         return obj.user==request.user or obj.events.organizer==request.user
    #     else:
    #         # but only customer of booking can update/delete
    #         return obj.user==request.user
    #
    #
    #