import json
from .repository import save_student_entry , activate_field_repo, get_all_submissions_clean , add_form_field_repo , deactivate_field_repo ,get_form_fields
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt



@csrf_exempt
def submit_form(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            result = save_student_entry(data)
            if result != "OK":   
                return JsonResponse({"error": result}, status=400)

            return JsonResponse({"message": "form submitted successfully"}, status=201)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"error": "Invalid HTTP method"}, status=405)




def view_submissions(request):
    try:
        data = get_all_submissions_clean()
        return JsonResponse(data, safe=False, status=200)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
    



def view_fields(request):
    try:
        data = get_form_fields()
        return JsonResponse(data, safe=False, status=200)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

    

@csrf_exempt
def add_form_field(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        result = add_form_field_repo(data)

        if result != "OK":
            return JsonResponse({"error": result}, status=400)

        return JsonResponse({"message": "Field added successfully"}, status=201)

    return JsonResponse({"error": "Invalid HTTP method"}, status=405)


@csrf_exempt
def deactivate_form_field(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        label = data.get("field_label")
        result = deactivate_field_repo(label)

        if result != "OK":
            return JsonResponse({"error": result}, status=400)

        return JsonResponse({"message": "Field deactivated"}, status=200)

    return JsonResponse({"error": "Invalid HTTP method"}, status=405)



@csrf_exempt
def activate_form_field(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))
        label = data.get("field_label")
        result = activate_field_repo(label)

        if result != "OK":
            return JsonResponse({"error": result}, status=400)

        return JsonResponse({"message": "Field activated successfully"}, status=200)

    return JsonResponse({"error": "Invalid HTTP method"}, status=405)


