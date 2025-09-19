from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Person(AbstractUser):
    F_Name = models.CharField(max_length=50, blank = True)
    L_Name = models.CharField(max_length=50, blank = True)
    password = models.CharField(max_length= 30)
    email = models.CharField(max_length=50)

    def __str__(self):
        return self.username
    
class Team(models.Model):
    Profile = models.ImageField(upload_to="uploaded_image")
    F_Name = models.CharField(max_length = 30)
    L_Name = models.CharField(max_length = 30)
    Job = models.CharField(max_length = 30)

    def __str__(self):
        return self.F_Name + ' ' + self.L_Name
    
class Comment(models.Model):
    F_Name = models.CharField(max_length=50)
    L_Name = models.CharField(max_length=50)
    E_mail = models.ForeignKey(Person, on_delete = models.CASCADE)
    topic = models.CharField()
    message = models.TextField(max_length = 1028)
    # check = models.BooleanField(default = False)

    def __str__(self):
        return self.F_Name + ' ' + self.L_Name
    
class Service(models.Model):
    Image = models.ImageField(upload_to = "uploaded_image", blank = True)
    service = models.CharField()
    Info_service = models.TextField()
    Use = models.ManyToManyField("Useful")

    def __str__(self):
        return self.service

class Useful(models.Model):
    Use = models.CharField()

    def __str__(self):
        return self.Use
