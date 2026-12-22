from django.shortcuts import render
from .serializer import CategorySerializer,FoodSerializer
from .models import Category,Food
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(["GET"])
def all(request):
    Food_obj=Food.objects.all()
    Category_obj=Category.objects.all()
    FoodSerializer_obj=FoodSerializer(Food_obj,many=True)
    CategorySerializer_obj=CategorySerializer(Category_obj)
    Food_json_obj=FoodSerializer_obj.data
    Category_json_obj=CategorySerializer_obj.data
    print(Food_json_obj)
    print(Category_json_obj)
    return Response(Food_json_obj,Category_json_obj)

@api_view("POST")
def add_food(request):
    data=Food.objects.all()
    FoodSerializer_obj=FoodSerializer(data)
    print(FoodSerializer_obj.is_valid())
    if FoodSerializer_obj.is_valid():
        return Response("Food added")
    else:
        return Response(FoodSerializer_obj.errors)

@api_view(["PUT"])
def update_food(request,id):
    data=Food.objects.get(id=id) 
    print(data)   
    Food_obj=Food() 
    FoodSerializer_obj=FoodSerializer(Food_obj,partial=True,)
    print(FoodSerializer_obj.is_valid())
    if FoodSerializer_obj.is_valid():
        return Response("Food updated")
    else:
        return Response(FoodSerializer_obj.errors)

@api_view(["DELETE"])
def delete_food(request,id):
    data=request.objects.get(id=id)
    print(data)
    Food.delete()

@api_view(["POST"])
def add_category(request):
    Category_obj=Category.objects.all()
    print(Category_obj)
    CategorySerializer_obj=CategorySerializer(Category_obj)
    print(CategorySerializer_obj.is_valid())
    if CategorySerializer_obj.is_valid():
        return Response("Category added")
    else:
        return Response(CategorySerializer_obj.errors)

@api_view(["POST"])
def update_category(request,id):
    Category_obj=Category.objects.get(id=id)
    print(Category_obj)
    CategorySerializer_obj=CategorySerializer(Category_obj,partial=True)
    print(CategorySerializer_obj.is_valid())
    if CategorySerializer_obj.is_valid():
        return Response("Category updated")
    else:
        return Response(CategorySerializer_obj.errors)

    




 


    



    








# Create your views here.
