from django.db import models

# Create your models here.
class User_registrationDb(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField(max_length=50,null=True,blank=True)
    password=models.CharField(max_length=50,null=True,blank=True)
    confirm_password=models.CharField(max_length=50,null=True,blank=True)

class ContactUsDb(models.Model):
    customer_name=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField(max_length=100,null=True,blank=True)
    phone=models.CharField(max_length=100,null=True,blank=True)
    project=models.CharField(max_length=100,null=True,blank=True)
    subject=models.CharField(max_length=100,null=True,blank=True)
    message=models.CharField(max_length=300,null=True,blank=True)