from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer


class VendorProductMappingListCreateAPIView(APIView):
    """List and create vendor-product mappings."""

    @swagger_auto_schema(
        operation_summary="List Vendor-Product Mappings",
        operation_description="Retrieve a list of vendor-product mappings. Defaults to active mappings only.",
        manual_parameters=[
            openapi.Parameter(
                'vendor_id',
                openapi.IN_QUERY,
                description='Filter mappings by vendor id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'product_id',
                openapi.IN_QUERY,
                description='Filter mappings by product id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: VendorProductMappingSerializer(many=True)},
    )
    def get(self, request):
        queryset = VendorProductMapping.objects.all()
        vendor_id = request.query_params.get('vendor_id')
        product_id = request.query_params.get('product_id')
        is_active = request.query_params.get('is_active')

        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        if vendor_id:
            queryset = queryset.filter(vendor_id=vendor_id)
        if product_id:
            queryset = queryset.filter(product_id=product_id)

        serializer = VendorProductMappingSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Vendor-Product Mapping",
        request_body=VendorProductMappingSerializer,
        responses={201: VendorProductMappingSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = VendorProductMappingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class VendorProductMappingDetailAPIView(APIView):
    """Retrieve, update, or delete a specific vendor-product mapping."""

    def get_object(self, pk):
        try:
            return VendorProductMapping.objects.get(pk=pk)
        except VendorProductMapping.DoesNotExist:
            raise NotFound('VendorProductMapping not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Vendor-Product Mapping",
        responses={200: VendorProductMappingSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)
        serializer = VendorProductMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Vendor-Product Mapping",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)
        serializer = VendorProductMappingSerializer(mapping, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Vendor-Product Mapping",
        request_body=VendorProductMappingSerializer,
        responses={200: VendorProductMappingSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)
        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Vendor-Product Mapping",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)
        mapping.is_active = False
        mapping.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
