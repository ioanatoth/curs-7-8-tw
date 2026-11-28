from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_GET

STUDENTS = [
    {"id": 1, "name": "Ana Popescu", "program": "CTI", "year": 2},
    {"id": 2, "name": "Radu Ionescu", "program": "IS", "year": 3},
]
@require_GET
def student_list(request: HttpRequest) -> JsonResponse:
    return JsonResponse({"students": STUDENTS}, status=200)
    # Notă: dacă testul existent așteaptă direct o listă JSON în loc de {"students": ...},
    # folosește: return JsonResponse(STUDENTS, safe=False, status=200)

@require_GET
def student_detail(request: HttpRequest, student_id: int) -> JsonResponse:
    student = next((s for s in STUDENTS if s.get("id") == student_id), None)
    if student is None:
        return JsonResponse({"error": "Student not found"}, status=404)
    return JsonResponse(student, status=200)

@require_GET
def health(request: HttpRequest) -> JsonResponse:
    return JsonResponse({"status": "ok"}, status=200)