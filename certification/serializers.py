from rest_framework import serializers
from .models import Certification


class CertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certification
        fields = '__all__'

    def validate_code(self, value):
        if self.instance and self.instance.code != value:
            if Certification.objects.filter(code=value).exists():
                raise serializers.ValidationError("Code must be unique.")
        elif not self.instance and Certification.objects.filter(code=value).exists():
            raise serializers.ValidationError("Code must be unique.")
        return value
