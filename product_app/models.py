from django.db import models

# Create your models here.
class reg_table(models.Model):
    firstname=models.CharField(max_length=25)
    lastname=models.CharField(max_length=25)
    email=models.EmailField()
    password=models.CharField(max_length=25)
    confirmpassword=models.CharField(max_length=25)

class product_table(models.Model):
    productID=models.IntegerField()
    productname=models.CharField(max_length=25)
    category=models.CharField(max_length=25)
    suppliername=models.CharField(max_length=25)
    purchaseprice=models.IntegerField()
    sellingprice=models.IntegerField()
    quantity=models.IntegerField()
    discount=models.IntegerField()