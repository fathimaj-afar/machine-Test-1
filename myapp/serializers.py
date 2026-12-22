from rest_framework import serializers
from .models import Category
from .models import Food

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        feilds="__all__"
        
class FoodSerializers(serializers.ModelSerializer):
    category=CategorySerializers()
    class Meta:
        model=Food
        fields="__all__"
    def create(self,validated_data):
        category_data=validated_data.pop("category")
        category=Category.objects.create(**validated_data)
        food=Food.objects.create(
            category=category,
            **validated_data
        )
        return Food
    