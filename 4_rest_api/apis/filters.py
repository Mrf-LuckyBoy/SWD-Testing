from django_filters import FilterSet, filters

from .models import ClassRoom, School, Sex, Student, Teacher


class SchoolFilter(FilterSet):
    name = filters.CharFilter(field_name="school_name", lookup_expr="icontains")

    class Meta:
        model = School
        fields = ("name",)


class ClassroomFilter(FilterSet):
    school_name = filters.CharFilter(
        field_name="school__school_name",
        lookup_expr="icontains",
    )

    class Meta:
        model = ClassRoom
        fields = ("school", "school_name")


class PersonFilter(FilterSet):
    firstname = filters.CharFilter(field_name="name", lookup_expr="icontains")
    lastname = filters.CharFilter(field_name="surname", lookup_expr="icontains")
    gender = filters.TypedChoiceFilter(field_name="sex", choices=Sex.choices, coerce=int)


class StudentFilter(PersonFilter):
    school = filters.ModelChoiceFilter(
        field_name="class_room__school", queryset=School.objects.all()
    )
    classroom = filters.ModelChoiceFilter(
        field_name="class_room", queryset=ClassRoom.objects.all()
    )

    class Meta:
        model = Student
        fields = ("school", "classroom", "firstname", "lastname", "gender")


class TeacherFilter(PersonFilter):
    school = filters.ModelChoiceFilter(method="filter_school", queryset=School.objects.all())
    classroom = filters.ModelChoiceFilter(
        field_name="classrooms", queryset=ClassRoom.objects.all()
    )

    class Meta:
        model = Teacher
        fields = ("school", "classroom", "firstname", "lastname", "gender")

    def filter_school(self, queryset, _name, school):
        classroom = self.form.cleaned_data.get("classroom")
        if classroom is None:
            return queryset.filter(classrooms__school=school).distinct()
        if classroom.school_id != school.pk:
            return queryset.none()
        return queryset
