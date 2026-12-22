from django.db import models

class Category(models.Model):
    category_id=models.AutoField(primary_key=True)
    category_name=models.CharField(max_length=30)
    
class Food(models.Model):
    food_id=models.AutoField(primary_key=True)
    food_name=models.CharField(max_length=30)
    food_price=models.IntegerField()
    food_quantity=models.IntegerField()
    food_image=models.ImageField(upload_to='/pic',null=True)
    category=models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

