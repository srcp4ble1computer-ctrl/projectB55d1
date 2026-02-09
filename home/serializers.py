from rest_framework import serializers

from .models import product,carsmarket

class ProductSerializer(serializers.ModelSerializer):
          class Meta:
              model=product
              fields='__all__'
              
class CarsmarketSerializer(serializers.ModelSerializer):
         class Meta:
             model=carsmarket
             fields='__all__'
             
        