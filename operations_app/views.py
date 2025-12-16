from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from celery.result import AsyncResult
from myapp.celery import app as celery_app
from .tasks import fibonacci, nth_prime, summatory


@csrf_exempt
def calculate_fibonacci(request):
    if request.method == "POST":
        try:
            N = int(request.POST.get("N"))
            result = fibonacci.delay(N)
            return JsonResponse(
                {"task_id": result.task_id, "status": "Task submitted successfully!"},
                status=200,
            )
        except ValueError:
            return JsonResponse({"error": "Invalid N value provided."}, status=400)
    else:
        return JsonResponse({"error": "Only POST method is allowed."}, status=405)


@csrf_exempt
def calculate_prime(request):
    if request.method == "POST":
        try:
            N = int(request.POST.get("N"))
            result = nth_prime.delay(N)
            return JsonResponse(
                {"task_id": result.task_id, "status": "Task submitted successfully!"},
                status=200,
            )
        except ValueError:
            return JsonResponse({"error": "Invalid N value provided."}, status=400)
    else:
        return JsonResponse({"error": "Only POST method is allowed."}, status=405)
    
@csrf_exempt
def calculate_summatory(request):
    if request.method == "POST":
        try:
            N = int(request.POST.get("N"))
            result = summatory.delay(N)
            return JsonResponse(
                {"task_id": result.task_id, "status": "Task submitted successfully!"},
                status=200,
            )
        except ValueError:
            return JsonResponse({"error": "Invalid N value provided."}, status=400)
    else:
        return JsonResponse({"error": "Only POST method is allowed."}, status=405)
    
@csrf_exempt
def get_task_result(request):
    if request.method == "GET":
        task_id = request.GET.get("task_id")
        if not task_id:
            return JsonResponse({"error": "task_id is not included."}, status=405)    
        print("task id ", task_id)
        task = AsyncResult(task_id, app=celery_app)
        print(task)
        if task.ready(): # Check if task is complete
            result = task.get() # Get the actual result
            return JsonResponse({'status': 'completed', 'result': result})
        else:
            return JsonResponse({'status': 'pending'})
    else:
        return JsonResponse({"error": "Only GET method is allowed."}, status=405)
    
