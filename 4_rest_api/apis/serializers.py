from django.db import transaction
from rest_framework import serializers

from .models import ClassRoom, School, Student, Teacher


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassRoom
        fields = ("id", "school", "year", "sec")
        read_only_fields = ("id",)


class ClassroomListSerializer(ClassroomSerializer):
    school_name = serializers.CharField(source="school.school_name", read_only=True)

    class Meta(ClassroomSerializer.Meta):
        fields = ClassroomSerializer.Meta.fields + ("school_name",)


class ClassroomTeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ("id", "name", "surname")


class ClassroomStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ("id", "name", "surname")


class ClassroomDetailSerializer(ClassroomListSerializer):
    teachers = ClassroomTeacherSerializer(many=True, read_only=True)
    students = ClassroomStudentSerializer(many=True, read_only=True)

    class Meta(ClassroomListSerializer.Meta):
        fields = ClassroomListSerializer.Meta.fields + ("teachers", "students")


class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = ("id", "school_name", "school_abbreviation")
        read_only_fields = ("id",)


class SchoolDetailSerializer(SchoolSerializer):
    classroom_count = serializers.SerializerMethodField()
    teacher_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()

    class Meta(SchoolSerializer.Meta):
        fields = SchoolSerializer.Meta.fields + (
            "classroom_count",
            "teacher_count",
            "student_count",
        )

    def get_classroom_count(self, school: School) -> int:
        return school.classrooms.count()

    def get_teacher_count(self, school: School) -> int:
        return Teacher.objects.filter(classrooms__school=school).distinct().count()

    def get_student_count(self, school: School) -> int:
        return Student.objects.filter(class_room__school=school).count()


class StudentSerializer(serializers.ModelSerializer):
    classroom = serializers.PrimaryKeyRelatedField(
        source="class_room",
        queryset=ClassRoom.objects.all(),
    )

    class Meta:
        model = Student
        fields = ("id", "name", "surname", "sex", "classroom")


class StudentDetailSerializer(StudentSerializer):
    classroom = ClassroomListSerializer(source="class_room", read_only=True)


class TeacherSerializer(serializers.ModelSerializer):
    classrooms = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=ClassRoom.objects.all(),
        required=False,
    )

    class Meta:
        model = Teacher
        fields = ("id", "name", "surname", "sex", "classrooms")

    @transaction.atomic
    def create(self, validated_data):
        return super().create(validated_data)

    @transaction.atomic
    def update(self, instance, validated_data):
        return super().update(instance, validated_data)


class TeacherDetailSerializer(TeacherSerializer):
    classrooms = ClassroomListSerializer(many=True, read_only=True)
