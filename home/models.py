from django.db import models

class Basic_user(models.Model):

    ROLE_CHOICES = [
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,default='student'
    )
    dept_roll = models.CharField(max_length=100,default=100)    
    profile_pic = models.ImageField(
        upload_to='profile_pics/',
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    def __str__(self):
        return self.full_name


class Teacher(models.Model):

    user = models.OneToOneField(
        Basic_user,
        on_delete=models.CASCADE
    )

    department = models.CharField(max_length=100)

    def __str__(self):
        return self.user.full_name


class Student(models.Model):

    user = models.OneToOneField(
        Basic_user,
        on_delete=models.CASCADE
    )

    roll_no = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.user.full_name
    
    
    
    
class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present','Present'),
        ('Absent','Absent'),
        ('Late','Late'),
    ]

    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name="attendance")
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE)
    attendance_date = models.DateField()
    status = models.CharField(max_length=10,choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('student','attendance_date')

    def __str__(self):
        return f"{self.student.user.full_name} - {self.attendance_date}"
    
    
