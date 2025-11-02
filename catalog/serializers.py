from rest_framework import serializers
from .models import Category, ModelProduct

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id','name','slug','description')

class ModelProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(write_only=True, source='category', queryset=Category.objects.all())

    class Meta:
        model = ModelProduct
        fields = ('id','name','sku','category','category_id','price','description','is_active','created_at','updated_at')
        read_only_fields = ('id','created_at','updated_at')
