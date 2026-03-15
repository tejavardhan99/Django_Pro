from rest_framework import serializers
from .models import Vendor

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = '__all__'

    def validate_code(self, value):
        if self.instance and self.instance.code != value:
            if Vendor.objects.filter(code=value).exists():
                raise serializers.ValidationError("Code must be unique.")
        elif not self.instance and Vendor.objects.filter(code=value).exists():
            raise serializers.ValidationError("Code must be unique.")
        return value