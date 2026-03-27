from django.shortcuts import render,redirect
from .models import Createacccount
# Create your views here.
def signup ( request):
    if request.method == "POST":
        user_first_name = request.POST.get("input_first_name")
        user_last_name = request.POST.get("input_last_name")
        user_middle_name = request.POST.get("input_middle_name")
        user_email = request.POST.get("input_email")
        user_phone_number = request.POST.get("input_phone")

        # STRICT VALIDATION
        if not user_first_name or not user_last_name or not user_email or not user_phone_number:
            return render(request, "account/signup.html", {
                "error": "All required fields are required"
            })

        Createacccount.objects.create(
            first_name = user_first_name,
            last_name = user_last_name,
            middle_name = user_middle_name,
            email = user_email,
            phone_number = user_phone_number,
        )
        return redirect("dashboard:_dashboard")

    return render(request, "account/signup.html")

