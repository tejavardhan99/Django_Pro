from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

    def validate_code(self, value):
        if self.instance and self.instance.code != value:
            if Product.objects.filter(code=value).exists():
                raise serializers.ValidationError("Code must be unique.")
        elif not self.instance and Product.objects.filter(code=value).exists():
            raise serializers.ValidationError("Code must be unique.")
        return value