from rest_framework import serializers
from .models import Category
from .models import Food

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        feilds="__all__"
        
