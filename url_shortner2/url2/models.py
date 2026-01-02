from django.db import models

# Create your models here.

class User(models.Model):
    def __str__(self):
        return self.user_name
    user_name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=50)
    otp=models.CharField(max_length=10,default="")   #otp and is_verified dono baad me table coloum liye the 
    is_verified=models.IntegerField(default=0)              

class Url(models.Model):
    def __str__(self):
        return self.short_url
    long_url=models.CharField(max_length=500)
    short_url=models.CharField(max_length=100)
    user_id=models.IntegerField()