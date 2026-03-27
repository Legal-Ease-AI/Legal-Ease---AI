from django.shortcuts import render
# from accounts.models import Createacccount

# Create your views here.
def dashboard (request):
    #  user_data = Createacccount.objects.all()

    #  data = {
    #     "user_data":user_data
    # }
     return render (request,"Dashboard/dashboard.html")