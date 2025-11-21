from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import UserProfile

@csrf_exempt
def users_list(request):
    
    
    # GET Return all users

    if request.method == "GET":
        users = UserProfile.objects.all().values()
        return JsonResponse(list(users), safe=False)
    

    if request.method == "POST":
        try:
            body = json.loads(request.body)  
            name = body.get("name")
            email = body.get("email")
            age = body.get("age")

            
            if not name or not email or not age:
                return JsonResponse(
                    {"error": "name, email, and age are required"},
                    status=400
                )

            
            user = UserProfile.objects.create(
                name=name,
                email=email,
                age=age
            )

            return JsonResponse(
                {"message": "User created", "id": user.id},
                status=201
            )

        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

   
    
    return JsonResponse({"error": "Method not allowed"}, status=405)
