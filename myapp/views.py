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

@api_view(["POST"])
def add_food(req):
    print(req.data)
    food_data_obj=FoodSerializers(data=req.data)
    print(food_data_obj.is_valid())
    if food_data_obj.is_valid():
        food_data_obj.save()
        return Response("Food added successfully")
    return Response(food_data_obj.errors)

@api_view(["PUT"])
def update_food(req,id):
    print(req.data)
    food_data=Food.objects.get(food_id=id)
    food_data_obj=FoodSerializers(data=req.data,instance=food_data,partial=True)
    print(food_data_obj.is_valid())
    if food_data_obj.is_valid():
        food_data_obj.save()
        return Response("Food updated successfully")
    return Response(food_data_obj.errors)

@api_view(["DELETE"])
def delete_food(req,id):
    food_data=Food.objects.get(food_id=id)
    food_data.delete()
    return Response("Food deleted successffully")

#CATEGORY CRUD OPERATIONS

@api_view(["GET"])
def all_category(req):
    category_data=Category.objects.all()
    category_data_obj=CategorySerializers(category_data,many=True)
    category_json_data=category_data_obj.data
    return Response(category_json_data)

@api_view(["GET"])
def single_category(req,id):
    category_data=Category.objects.get(category_id=id)
    category_data_obj=CategorySerializers(category_data,many=False)
    category_json_data=category_data_obj.data
    return Response(category_json_data)

@api_view(["POST"])
def add_category(req):
    print(req.data)
    category_data=CategorySerializers(data=req.data)
    print(category_data.is_valid())
    if category_data.is_valid():
        category_data.save()
        return Response("category added successfully")
    return Response(category_data.errors)

@api_view(["PUT"])
def update_category(req,id):
    print(req.data)
    category_data=Category.objects.get(category_id=id)
    category_data_obj=CategorySerializers(data=req.data,instance=category_data,partial=True)
    print(category_data_obj.is_valid())
    if category_data_obj.is_valid():
        category_data_obj.save()
        
        return Response("category updated successfully")
    return Response(category_data_obj.errors)

@api_view(["DELETE"])
def delete_category(req,id):
    category_data=Category.objects.get(category_id=id)
    category_data.delete()
    return Response("DELETED success fully")
