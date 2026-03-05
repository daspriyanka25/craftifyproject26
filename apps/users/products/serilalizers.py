from rest_framework import serializers
from .models import Product, Category, ProductImage


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        Fields = ['id', 'Image', 'is_primary']
  
  
class ProductSerializer(serializers.ModelSerlializer):
      images = ProductImageSerializer(many=True, read_only=True)
      Category_name = serializers.Charfield(source='category.name', read_only=True)
      seller_name =  