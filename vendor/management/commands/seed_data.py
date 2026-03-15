from django.core.management.base import BaseCommand

from certification.models import Certification
from course.models import Course
from product.models import Product
from vendor.models import Vendor
from course_certification_mapping.models import CourseCertificationMapping
from product_course_mapping.models import ProductCourseMapping
from vendor_product_mapping.models import VendorProductMapping


class Command(BaseCommand):
    help = "Seed sample data for vendors, products, courses, certifications, and mappings."

    def handle(self, *args, **options):
        # Create master records
        vendor, _ = Vendor.objects.get_or_create(
            code="VENDOR_001",
            defaults={
                "name": "Example Vendor",
                "description": "A sample vendor for demo purposes.",
                "is_active": True,
            },
        )
        product, _ = Product.objects.get_or_create(
            code="PRODUCT_001",
            defaults={
                "name": "Example Product",
                "description": "A sample product.",
                "is_active": True,
            },
        )
        course, _ = Course.objects.get_or_create(
            code="COURSE_001",
            defaults={
                "name": "Example Course",
                "description": "A sample course.",
                "is_active": True,
            },
        )
        certification, _ = Certification.objects.get_or_create(
            code="CERT_001",
            defaults={
                "name": "Example Certification",
                "description": "A sample certification.",
                "is_active": True,
            },
        )

        # Create mapping records
        VendorProductMapping.objects.get_or_create(
            vendor=vendor,
            product=product,
            defaults={"primary_mapping": True, "is_active": True},
        )
        ProductCourseMapping.objects.get_or_create(
            product=product,
            course=course,
            defaults={"primary_mapping": True, "is_active": True},
        )
        CourseCertificationMapping.objects.get_or_create(
            course=course,
            certification=certification,
            defaults={"primary_mapping": True, "is_active": True},
        )

        self.stdout.write(self.style.SUCCESS("Seed data created / verified successfully."))
