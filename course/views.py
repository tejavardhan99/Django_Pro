from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Course
from .serializers import CourseSerializer


class CourseListCreateAPIView(APIView):
    """List and create courses."""

    @swagger_auto_schema(
        operation_summary="List Courses",
        operation_description="Retrieve a list of courses. Defaults to active courses only.",
        manual_parameters=[
            openapi.Parameter(
                'product_id',
                openapi.IN_QUERY,
                description='Filter courses by product id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: CourseSerializer(many=True)},
    )
    def get(self, request):
        queryset = Course.objects.all()
        product_id = request.query_params.get('product_id')
        is_active = request.query_params.get('is_active')

        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        if product_id:
            queryset = queryset.filter(productcoursemapping__product_id=product_id).distinct()

        serializer = CourseSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Course",
        request_body=CourseSerializer,
        responses={201: CourseSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CourseDetailAPIView(APIView):
    """Retrieve, update, or delete a specific course."""

    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            raise NotFound('Course not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Course",
        responses={200: CourseSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Course",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Course",
        request_body=CourseSerializer,
        responses={200: CourseSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        course = self.get_object(pk)
        serializer = CourseSerializer(course, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Course",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        course = self.get_object(pk)
        course.is_active = False
        course.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
