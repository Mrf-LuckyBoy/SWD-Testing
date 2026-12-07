from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apis.views.v1.class_room import ClassRoomViewSet
from apis.views.v1.school import SchoolViewSet
from apis.views.v1.student import StudentViewSet
from apis.views.v1.teacher import TeacherViewSet


router = DefaultRouter()
router.register("schools", SchoolViewSet)
router.register("classrooms", ClassRoomViewSet)
router.register("students", StudentViewSet)
router.register("teachers", TeacherViewSet)

api_v1_urls = (router.urls, 'v1')

urlpatterns = [
    path('v1/', include(api_v1_urls))
]
