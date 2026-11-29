from rest_framework.permissions import BasePermission
from programs.models import Course

class IsCourseOwner(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated and request.user.role=="trainer"
        )

    def has_object_permission(self, request, view, obj):

        if isinstance(obj,Course):

            return request.user==obj.trainer

        return request.user==obj.course.trainer