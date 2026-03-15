from rest_framework import serializers
from .models import VendorProductMapping


class VendorProductMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorProductMapping
        fields = '__all__'

    def validate(self, data):
        # Support partial updates by falling back to existing instance values
        vendor = data.get('vendor') or (self.instance.vendor if self.instance else None)
        product = data.get('product') or (self.instance.product if self.instance else None)
        primary_mapping = data.get('primary_mapping', getattr(self.instance, 'primary_mapping', False))

        if not vendor or not product:
            raise serializers.ValidationError('Both vendor and product are required.')

        # Prevent duplicate mapping
        existing = VendorProductMapping.objects.filter(vendor=vendor, product=product)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError('This vendor-product mapping already exists.')

        if primary_mapping:
            # Ensure only one primary mapping per vendor
            existing_primary = VendorProductMapping.objects.filter(
                vendor=vendor, primary_mapping=True
            )
            if self.instance:
                existing_primary = existing_primary.exclude(pk=self.instance.pk)
            if existing_primary.exists():
                raise serializers.ValidationError('Only one primary mapping is allowed per vendor.')

        return data
