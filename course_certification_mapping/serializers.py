from rest_framework import serializers
from .models import CourseCertificationMapping


class CourseCertificationMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseCertificationMapping
        fields = '__all__'

    def validate(self, data):
        # Support partial updates by falling back to existing instance values
        course = data.get('course') or (self.instance.course if self.instance else None)
        certification = data.get('certification') or (self.instance.certification if self.instance else None)
        primary_mapping = data.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        if not course or not certification:
            raise serializers.ValidationError('Both course and certification are required.')

        # Prevent duplicate mapping
        existing = CourseCertificationMapping.objects.filter(course=course, certification=certification)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError('This course-certification mapping already exists.')

        if primary_mapping:
            # Ensure only one primary mapping per course
            existing_primary = CourseCertificationMapping.objects.filter(
                course=course, primary_mapping=True
            )
            if self.instance:
                existing_primary = existing_primary.exclude(pk=self.instance.pk)
            if existing_primary.exists():
                raise serializers.ValidationError('Only one primary mapping is allowed per course.')

        return data
