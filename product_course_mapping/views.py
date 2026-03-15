from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer


class ProductCourseMappingListCreateAPIView(APIView):
    """List and create product-course mappings."""

    @swagger_auto_schema(
        operation_summary="List Product-Course Mappings",
        operation_description="Retrieve a list of product-course mappings. Defaults to active mappings only.",
        manual_parameters=[
            openapi.Parameter(
                'product_id',
                openapi.IN_QUERY,
                description='Filter mappings by product id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'course_id',
                openapi.IN_QUERY,
                description='Filter mappings by course id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: ProductCourseMappingSerializer(many=True)},
    )
    def get(self, request):
        queryset = ProductCourseMapping.objects.all()
        product_id = request.query_params.get('product_id')
        course_id = request.query_params.get('course_id')
        is_active = request.query_params.get('is_active')

        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        if product_id:
            queryset = queryset.filter(product_id=product_id)
        if course_id:
            queryset = queryset.filter(course_id=course_id)

        serializer = ProductCourseMappingSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Product-Course Mapping",
        request_body=ProductCourseMappingSerializer,
        responses={201: ProductCourseMappingSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = ProductCourseMappingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ProductCourseMappingDetailAPIView(APIView):
    """Retrieve, update, or delete a specific product-course mapping."""

    def get_object(self, pk):
        try:
            return ProductCourseMapping.objects.get(pk=pk)
        except ProductCourseMapping.DoesNotExist:
            raise NotFound('ProductCourseMapping not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Product-Course Mapping",
        responses={200: ProductCourseMappingSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Product-Course Mapping",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Product-Course Mapping",
        request_body=ProductCourseMappingSerializer,
        responses={200: ProductCourseMappingSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)
        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Product-Course Mapping",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)
        mapping.is_active = False
        mapping.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
