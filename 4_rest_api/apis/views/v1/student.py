from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apis.filters import StudentFilter
from apis.models import Student
from apis.serializers import StudentDetailSerializer, StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    http_method_names = ("get", "post", "put", "delete", "head", "options")
    queryset = Student.objects.select_related("class_room__school")
    serializer_class = StudentSerializer
    filterset_class = StudentFilter
    authentication_classes = ()
    permission_classes = (AllowAny,)

    def get_serializer_class(self):
        if self.action == "retrieve":
            return StudentDetailSerializer
        return super().get_serializer_class()

    def filter_queryset(self, queryset):
        if self.action == "list":
            return super().filter_queryset(queryset)
        return queryset

    def destroy(self, request, *args, **kwargs):
        super().destroy(request, *args, **kwargs)
        return Response({"detail": "Student deleted successfully."})
