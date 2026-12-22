from rest_framework import serializers
from .models import Food,Category
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        models=Category
        field="__all__"