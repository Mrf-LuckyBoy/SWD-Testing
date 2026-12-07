from django.db.models import Prefetch, ProtectedError
from rest_framework import status, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apis.filters import TeacherFilter
from apis.models import ClassRoom, Teacher
from apis.serializers import TeacherDetailSerializer, TeacherSerializer


class TeacherViewSet(viewsets.ModelViewSet):
    http_method_names = ("get", "post", "put", "delete", "head", "options")
    queryset = Teacher.objects.prefetch_related(
        Prefetch("classrooms", queryset=ClassRoom.objects.select_related("school"))
    )
    serializer_class = TeacherSerializer
    filterset_class = TeacherFilter
    authentication_classes = ()
    permission_classes = (AllowAny,)

    def get_serializer_class(self):
        if self.action == "retrieve":
            return TeacherDetailSerializer
        return super().get_serializer_class()

    def filter_queryset(self, queryset):
        if self.action == "list":
            return super().filter_queryset(queryset)
        return queryset

    def destroy(self, request, *args, **kwargs):
        try:
            super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Cannot delete a teacher with classroom assignments."},
                status=status.HTTP_409_CONFLICT,
            )
        return Response({"detail": "Teacher deleted successfully."})
