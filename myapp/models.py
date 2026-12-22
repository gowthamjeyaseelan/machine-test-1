from django.db import models
class Category(models.Model):
    category_type=models.CharField(max_length=230)

class Food(models.Model):
    food_name=models.CharField(max_length=230)
    food_price=models.IntegerField()
    food_image=models.ImageField(upload_to="foodimage")
# Create your models here.
