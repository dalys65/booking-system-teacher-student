from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):
    User_types = (
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    )
    user_type = models.CharField(max_length=10, choices=User_types, default='student')
    cohort = models.ForeignKey('Cohort', on_delete=models.SET_NULL, null=True, blank=True)
    modules = models.ManyToManyField('Module', blank=True)


class Module(models.Model):
    name = models.CharField(max_length=40, blank=True)

    def __str__(self):
        return self.name


cohort_name=(
    ('ec 1','EC 1'),
    ('ec 2', 'EC 2'),
    ('ec 3','EC 3'),
    ('ec 4','EC 4'),
)

class Cohort(models.Model):
    id = models.AutoField(primary_key=True)
    cohort_name = models.CharField(max_length=8, choices=cohort_name, default=False)

    def __str__(self):
        return self.cohort_name


class Room(models.Model):
    id = models.AutoField(primary_key=True)
    number = models.IntegerField(default=1)
    number_of_seats = models.IntegerField(default=1)

    def __str__(self):
        return str(self.id)

class_types = (
    ('lecture','Lecture'),
    ('lab', 'Lab'),
    ('seminar','Seminar'),
)

activity_types=(('study','study'),
                ('meeting','meeting'),
                ('practice','practice'),)


class Booking(models.Model):
    id = models.AutoField(primary_key=True)
    date = models.DateField(blank=True, null=True)
    start_time = models.TimeField(null=False, blank=False)
    end_time = models.TimeField(null=False, blank=False)
    duration = models.IntegerField(default=0)
    class_type = models.CharField(max_length=10, choices=class_types, default=False)
    activity_types = models.CharField(max_length=10, choices=activity_types, default=False)
    room = models.ForeignKey(Room, on_delete=models.CASCADE, default=False)
    module = models.ForeignKey(Module, on_delete=models.CASCADE, default=False)
    cohort = models.ForeignKey(Cohort, on_delete=models.CASCADE, default=False)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, default=False)



    