# Django Pro - Modular Entity & Mapping API

This project implements a modular backend system using **Django**, **Django REST Framework**, **APIView-only endpoints**, and **drf-yasg** for documentation.

## ✅ Features

- **Master entities**: Vendor, Product, Course, Certification
- **Mapping entities**: Vendor → Product, Product → Course, Course → Certification
- **CRUD APIs** (Create, Read, Update, Delete) using **APIView only**
- **Validation rules**:
  - Required fields enforced
  - Unique `code` per master entity
  - Prevent duplicate mappings
  - Only one `primary_mapping=True` per parent
- **Soft delete** via `is_active` (delete endpoints mark records inactive)
- **Filtering via query params**
- **Swagger & ReDoc documentation** via **drf-yasg**

## 🚀 Getting Started

### 1. Setup (Python + virtualenv)

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> If `requirements.txt` is missing, install:
> `pip install django djangorestframework drf-yasg`

### 3. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Run development server

```bash
python manage.py runserver
```

### 5. API Documentation

- Swagger UI: http://127.0.0.1:8000/swagger/
- ReDoc: http://127.0.0.1:8000/redoc/

## 📦 Apps Structure

Each app is self-contained and includes:
- `models.py`
- `serializers.py`
- `views.py` (APIView only)
- `urls.py`
- `admin.py`

### Master apps
- `vendor`
- `product`
- `course`
- `certification`

### Mapping apps
- `vendor_product_mapping`
- `product_course_mapping`
- `course_certification_mapping`

## 🧠 API Endpoints

| Resource | List/Create | Detail |
|---------|-------------|--------|
| Vendors | `GET /api/vendors/`<br>`POST /api/vendors/` | `GET /api/vendors/<id>/`<br>`PUT/PATCH/DELETE /api/vendors/<id>/` |
| Products | `GET /api/products/`<br>`POST /api/products/` | `GET /api/products/<id>/`<br>`PUT/PATCH/DELETE /api/products/<id>/` |
| Courses | `GET /api/courses/`<br>`POST /api/courses/` | `GET /api/courses/<id>/`<br>`PUT/PATCH/DELETE /api/courses/<id>/` |
| Certifications | `GET /api/certifications/`<br>`POST /api/certifications/` | `GET /api/certifications/<id>/`<br>`PUT/PATCH/DELETE /api/certifications/<id>/` |
| Vendor-Product Mappings | `GET /api/vendor-product-mappings/`<br>`POST /api/vendor-product-mappings/` | `GET /api/vendor-product-mappings/<id>/`<br>`PUT/PATCH/DELETE /api/vendor-product-mappings/<id>/` |
| Product-Course Mappings | `GET /api/product-course-mappings/`<br>`POST /api/product-course-mappings/` | `GET /api/product-course-mappings/<id>/`<br>`PUT/PATCH/DELETE /api/product-course-mappings/<id>/` |
| Course-Certification Mappings | `GET /api/course-certification-mappings/`<br>`POST /api/course-certification-mappings/` | `GET /api/course-certification-mappings/<id>/`<br>`PUT/PATCH/DELETE /api/course-certification-mappings/<id>/` |

## 🔎 Filtering Examples

- `/api/products/?vendor_id=1`
- `/api/courses/?product_id=2`
- `/api/certifications/?course_id=3`

Mapping list endpoints also support filtering by IDs (e.g., `/api/vendor-product-mappings/?vendor_id=1`).

## ✅ Notes

- Soft delete is implemented by setting `is_active = False` via the DELETE endpoints.
- Swagger docs include request/response schemas and query parameter documentation.

---

## 🧪 Seed Data

To populate the database with example master records and mappings, run:

```bash
python manage.py seed_data
```

---

If you’d like, I can also add unit tests for serializers and APIs.
