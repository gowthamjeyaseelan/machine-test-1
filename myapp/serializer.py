from rest_framework import serializers
from .models import Food,Category
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        models=Category
        field="__all__"

class FoodSerializer(serializers.ModelSerializer):
    class Meta:
        models=Food
        field="__all__"