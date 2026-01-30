from django.db import models

# Create your models here.
class CategoryDb(models.Model):
    c_name=models.CharField(max_length=40,null=True,blank=True)
    c_desc=models.CharField(max_length=40,null=True,blank=True)
    c_image=models.ImageField(upload_to="category images",null=True,blank=True)


class productsDb(models.Model):
    c_name=models.CharField(max_length=40,null=True,blank=True)
    product_name=models.CharField(max_length=140,null=True,blank=True)
    price=models.IntegerField(null=True,blank=True)
    short_desc=models.TextField(null=True,blank=True)
    description=models.TextField(null=True,blank=True)
    brand=models.CharField(max_length=70,null=True,blank=True)
    product_image1=models.ImageField(upload_to="Product images",null=True,blank=True)
    product_image2=models.ImageField(upload_to="Product images",null=True,blank=True)
    product_image3=models.ImageField(upload_to="Product images",null=True,blank=True)
