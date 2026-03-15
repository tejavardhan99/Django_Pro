from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Product
from .serializers import ProductSerializer


class ProductListCreateAPIView(APIView):
    """List and create products."""

    @swagger_auto_schema(
        operation_summary="List Products",
        operation_description="Retrieve a list of products. Defaults to active products only.",
        manual_parameters=[
            openapi.Parameter(
                'vendor_id',
                openapi.IN_QUERY,
                description='Filter products by vendor id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: ProductSerializer(many=True)},
    )
    def get(self, request):
        queryset = Product.objects.all()
        vendor_id = request.query_params.get('vendor_id')
        is_active = request.query_params.get('is_active')

        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        if vendor_id:
            queryset = queryset.filter(vendorproductmapping__vendor_id=vendor_id).distinct()

        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Product",
        request_body=ProductSerializer,
        responses={201: ProductSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ProductDetailAPIView(APIView):
    """Retrieve, update, or delete a specific product."""

    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise NotFound('Product not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Product",
        responses={200: ProductSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Product",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Product",
        request_body=ProductSerializer,
        responses={200: ProductSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Product",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        product = self.get_object(pk)
        product.is_active = False
        product.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
