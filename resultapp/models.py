from django.db import models
from django.utils import timezone

class Class(models.Model): # inherits from Django’s base Model class.
    class_name = models.CharField(max_length=80, null=True) #CharField is used for short text.
    class_numeric = models.IntegerField(null=True) # null=True allows the field to be empty in the database
    section = models.CharField(max_length=5, null=True)
    creation_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return f"{self.class_name} - {self.section}"
# __str__ special method in Python that improves how your object appears — 
# especially in Django Admin or Python shell.
# self is a reference to the current object instance of the class.
# It allows you to access attributes (like self.title) of that specific object.
# f-string ek aesa string hota hai jisme curly braces {} ke 
# andar variable ya expression direct likh sakte hain.


class Subject(models.Model):
    subject_name = models.CharField(max_length=100)
    subject_code = models.CharField(max_length=100, null=True, blank=True)
    creation_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.subject_name


class Student(models.Model):
    #This is a tuple of choices used for the gender field.
    #It restricts the gender input to either 'Male' or 'Female'.
    GENDER_CHOICES = (  
        ('Male', 'Male'), #('value_stored_in_database', 'label_shown_in_form')
        ('Female', 'Female'),
    )
    name = models.CharField(max_length=100, null=True)
    roll_id = models.CharField(max_length=100, null=True)
    email = models.EmailField(max_length=100, null=True) #EmailField ensures proper format like abc@example.com.
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True)
    dob = models.CharField(max_length=100, null=True)
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True)
    #Class delete ho jaye, but student profile safe rahe
    reg_date = models.DateTimeField(auto_now_add=True) # Set once and never changes.
    updation_date = models.DateTimeField(auto_now=True, null=True)
    status = models.IntegerField(default=1) # 1 = Active, 0 = Inactive.

    def __str__(self):
        return self.name

# ForeignKey ek aesa field hai jo ek table ko doosre table se jodta hai. 
# Ye doosre table ki primary key ko refer karta hai.
# UserId field User table se connected hai, 
# aur agar User delete hota hai toh usse related records bhi delete ho jaate hain.
# It's a ForeignKey relationship – one user can have many expenses.
class SubjectCombination(models.Model):
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True)
    #Class delete ho jaye, but combination safe rahe
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True)
    #Subject delete ho jaye, but combination safe rahe
    status = models.IntegerField(default=1)
    creation_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return f"{self.student_class} - {self.subject}"


class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    #Student delete ho to uska result bhi delete
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True)
    #Class delete ho, but result safe rahe
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True)
    #Subject delete ho, but result safe rahe
    marks = models.IntegerField(null=True)
    posting_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.marks}"


class Notice(models.Model):
    title = models.CharField(max_length=255, null=True)
    details = models.TextField(null=True)
    posting_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
