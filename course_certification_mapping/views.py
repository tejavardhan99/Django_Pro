from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer


class CourseCertificationMappingListCreateAPIView(APIView):
    """List and create course-certification mappings."""

    @swagger_auto_schema(
        operation_summary="List Course-Certification Mappings",
        operation_description="Retrieve a list of course-certification mappings. Defaults to active mappings only.",
        manual_parameters=[
            openapi.Parameter(
                'course_id',
                openapi.IN_QUERY,
                description='Filter mappings by course id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'certification_id',
                openapi.IN_QUERY,
                description='Filter mappings by certification id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: CourseCertificationMappingSerializer(many=True)},
    )
    def get(self, request):
        queryset = CourseCertificationMapping.objects.all()
        course_id = request.query_params.get('course_id')
        certification_id = request.query_params.get('certification_id')
        is_active = request.query_params.get('is_active')

        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        if course_id:
            queryset = queryset.filter(course_id=course_id)
        if certification_id:
            queryset = queryset.filter(certification_id=certification_id)

        serializer = CourseCertificationMappingSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Course-Certification Mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={201: CourseCertificationMappingSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = CourseCertificationMappingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CourseCertificationMappingDetailAPIView(APIView):
    """Retrieve, update, or delete a specific course-certification mapping."""

    def get_object(self, pk):
        try:
            return CourseCertificationMapping.objects.get(pk=pk)
        except CourseCertificationMapping.DoesNotExist:
            raise NotFound('CourseCertificationMapping not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Course-Certification Mapping",
        responses={200: CourseCertificationMappingSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        mapping = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(mapping)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Course-Certification Mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={200: CourseCertificationMappingSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        mapping = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(mapping, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Course-Certification Mapping",
        request_body=CourseCertificationMappingSerializer,
        responses={200: CourseCertificationMappingSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        mapping = self.get_object(pk)
        serializer = CourseCertificationMappingSerializer(mapping, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Course-Certification Mapping",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        mapping = self.get_object(pk)
        mapping.is_active = False
        mapping.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
