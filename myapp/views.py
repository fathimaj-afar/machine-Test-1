from django.shortcuts import render
from .models import Category
from .models import Food
from .serializers import CategorySerializers
from .serializers import FoodSerializers
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(["GET"])
def all_food(req):
    food_data=Food.objects.all()
    food_serializer_obj=FoodSerializers(food_data,many=True)
    food_json_data=food_serializer_obj.data
    return Response(food_json_data)
@api_view(["GET"])
def single_food(req,id):
    food_data=Food.objects.get(food_id=id)
    food_serializer_obj=FoodSerializers(food_data,many=False)
    food_json_data=food_serializer_obj.data
    return Response(food_json_data)



