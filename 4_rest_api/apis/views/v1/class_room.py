from django.db.models import ProtectedError
from rest_framework import mixins, status, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apis.filters import ClassroomFilter
from apis.models import ClassRoom
from apis.serializers import (
    ClassroomDetailSerializer,
    ClassroomListSerializer,
    ClassroomSerializer,
)


class ClassRoomViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    http_method_names = ("get", "post", "put", "delete")
    queryset = ClassRoom.objects.select_related("school")
    serializer_class = ClassroomSerializer
    filterset_class = ClassroomFilter
    authentication_classes = ()
    permission_classes = (AllowAny,)

    def get_serializer_class(self):
        if self.action == "list":
            return ClassroomListSerializer
        if self.action == "retrieve":
            return ClassroomDetailSerializer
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
                {"detail": "Cannot delete a classroom with assigned teachers or students."},
                status=status.HTTP_409_CONFLICT,
            )
        return Response({"detail": "Classroom deleted successfully."})
