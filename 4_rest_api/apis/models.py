from django.db import models

# Create your models here.

class BaseModel(models.Model):
    id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True


class Sex(models.IntegerChoices):
    UNKNOWN = 0, "Unknown"
    MALE = 1, "Male"
    FEMALE = 2, "Female"


class School(BaseModel):
    school_name = models.CharField(max_length=50)
    school_abbreviation = models.CharField(max_length=10)

    class Meta(BaseModel.Meta):
        abstract = False
        db_table = "school"

    def __str__(self):
        return self.school_name


class Teacher(BaseModel):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)

    sex = models.PositiveSmallIntegerField(
        choices=Sex.choices,
        default=Sex.UNKNOWN,
    )

    class Meta(BaseModel.Meta):
        abstract = False
        db_table = "teacher"

    def __str__(self):
        return f"{self.name} {self.surname}"


class ClassRoom(BaseModel):
    school = models.ForeignKey(
        School,
        on_delete=models.PROTECT,
        related_name="classrooms",
    )

    year = models.CharField(max_length=10)
    sec = models.CharField(max_length=50)

    teachers = models.ManyToManyField(
        Teacher,
        through="ClassTeacher",
        related_name="classrooms",
    )

    class Meta(BaseModel.Meta):
        abstract = False
        db_table = "class_room"

    def __str__(self):
        return f"{self.year}/{self.sec}"


class ClassTeacher(BaseModel):
    class_room = models.ForeignKey(
        ClassRoom,
        on_delete=models.PROTECT,
        db_column="class_id",
        related_name="class_teachers",
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.PROTECT,
        related_name="class_teachers",
    )

    class Meta(BaseModel.Meta):
        abstract = False
        db_table = "class_teacher"

        constraints = [
            models.UniqueConstraint(
                fields=["class_room", "teacher"],
                name="unique_class_teacher",
            )
        ]

    def __str__(self):
        return f"{self.class_room} - {self.teacher}"


class Student(BaseModel):
    class_room = models.ForeignKey(
        ClassRoom,
        on_delete=models.PROTECT,
        db_column="class_id",
        related_name="students",
    )

    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)

    sex = models.PositiveSmallIntegerField(
        choices=Sex.choices,
        default=Sex.UNKNOWN,
    )

    class Meta(BaseModel.Meta):
        abstract = False
        db_table = "student"

    def __str__(self):
        return f"{self.name} {self.surname}"
