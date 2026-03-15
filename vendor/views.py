from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Vendor
from .serializers import VendorSerializer


class VendorListCreateAPIView(APIView):
    """List and create vendors."""

    @swagger_auto_schema(
        operation_summary="List Vendors",
        operation_description="Retrieve a list of vendors. Defaults to active vendors only.",
        manual_parameters=[
            openapi.Parameter(
                'is_active',
                openapi.IN_QUERY,
                description='Filter by active status (true/false)',
                type=openapi.TYPE_BOOLEAN,
            ),
        ],
        responses={200: VendorSerializer(many=True)},
    )
    def get(self, request):
        queryset = Vendor.objects.all()
        is_active = request.query_params.get('is_active')
        if is_active is None:
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('true', '1'):
            queryset = queryset.filter(is_active=True)
        elif str(is_active).lower() in ('false', '0'):
            queryset = queryset.filter(is_active=False)

        serializer = VendorSerializer(queryset, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Create Vendor",
        request_body=VendorSerializer,
        responses={201: VendorSerializer, 400: 'Bad Request'},
    )
    def post(self, request):
        serializer = VendorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class VendorDetailAPIView(APIView):
    """Retrieve, update, or delete a specific vendor."""

    def get_object(self, pk):
        try:
            return Vendor.objects.get(pk=pk)
        except Vendor.DoesNotExist:
            raise NotFound('Vendor not found.')

    @swagger_auto_schema(
        operation_summary="Retrieve Vendor",
        responses={200: VendorSerializer, 404: 'Not Found'},
    )
    def get(self, request, pk):
        vendor = self.get_object(pk)
        serializer = VendorSerializer(vendor)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Update Vendor",
        request_body=VendorSerializer,
        responses={200: VendorSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def put(self, request, pk):
        vendor = self.get_object(pk)
        serializer = VendorSerializer(vendor, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partial Update Vendor",
        request_body=VendorSerializer,
        responses={200: VendorSerializer, 400: 'Bad Request', 404: 'Not Found'},
    )
    def patch(self, request, pk):
        vendor = self.get_object(pk)
        serializer = VendorSerializer(vendor, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete Vendor",
        responses={204: 'No Content', 404: 'Not Found'},
    )
    def delete(self, request, pk):
        vendor = self.get_object(pk)
        vendor.is_active = False
        vendor.save(update_fields=['is_active'])
        return Response(status=status.HTTP_204_NO_CONTENT)
