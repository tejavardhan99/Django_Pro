from rest_framework import serializers
from .models import ProductCourseMapping


class ProductCourseMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCourseMapping
        fields = '__all__'

    def validate(self, data):
        # Support partial updates by falling back to existing instance values
        product = data.get('product') or (self.instance.product if self.instance else None)
        course = data.get('course') or (self.instance.course if self.instance else None)
        primary_mapping = data.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        if not product or not course:
            raise serializers.ValidationError('Both product and course are required.')

        # Prevent duplicate mapping
        existing = ProductCourseMapping.objects.filter(product=product, course=course)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError('This product-course mapping already exists.')

        if primary_mapping:
            # Ensure only one primary mapping per product
            existing_primary = ProductCourseMapping.objects.filter(
                product=product, primary_mapping=True
            )
            if self.instance:
                existing_primary = existing_primary.exclude(pk=self.instance.pk)
            if existing_primary.exists():
                raise serializers.ValidationError('Only one primary mapping is allowed per product.')

        return data
