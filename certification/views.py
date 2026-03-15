from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Certification
from .serializers import CertificationSerializer


class CertificationListCreateAPIView(APIView):
    """List and create certifications."""

    @swagger_auto_schema(
        operation_summary="List Certifications",
        operation_description="Retrieve a list of certifications. Defaults to active certifications only.",
        manual_parameters=[
            openapi.Parameter(
                'course_id',
                openapi.IN_QUERY,
                description='Filter certifications by course id.',
                type=openapi.TYPE_INTEGER,
            ),
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: CertificationSerializer(many=True)},
    )
    def get(self, request):
        queryset = Certification.objects.all()
        course_id = request.query_params.get('course_id')
        is_active = request.query_params.get('is_active')

        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        if course_id:
            queryset = queryset.filter(coursecertificationmapping__course_id=course_id).distinct()

        serializer = CertificationSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Certification",
        request_body=CertificationSerializer,
        responses={201: CertificationSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = CertificationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CertificationDetailAPIView(APIView):
    """Retrieve, update, or delete a specific certification."""

    def get_object(self, pk):
        try:
            return Certification.objects.get(pk=pk)
        except Certification.DoesNotExist:
            raise NotFound('Certification not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Certification",
        responses={200: CertificationSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        certification = self.get_object(pk)
        serializer = CertificationSerializer(certification)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Certification",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        certification = self.get_object(pk)
        serializer = CertificationSerializer(certification, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Certification",
        request_body=CertificationSerializer,
        responses={200: CertificationSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        certification = self.get_object(pk)
        serializer = CertificationSerializer(certification, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Certification",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        certification = self.get_object(pk)
        certification.is_active = False
        certification.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
