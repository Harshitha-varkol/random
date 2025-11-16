from django.shortcuts import render
from .models import AadharDetails
from .models import Gender,State
from .forms import AadharInfo

# Create your views here.
def register(request):
    # if request.method=="POST":
    #     aadhar=request.POST.get('aadhar')
    #     first_name=request.POST.get('fname')
    #     last_name=request.POST.get('lname')
    #     father_name=request.POST.get('dadname')
    #     dob=request.POST.get('dob')
    #     phone=request.POST.get('phone')
    #     email=request.POST.get('mail')
    #     gender=request.POST.get('gen')
    #     address=request.POST.get('add')
    #     state=request.POST.get('state')
    #     photo=request.POST.get('pic')
    #     AadharDetails.objects.create(number=aadhar,first_name=first_name,last_name=last_name,father_name=father_name,dob=dob,phone=phone,mail=email,gender=gender,address=address,state=state,photo=photo)
    
        
    return render(request,'register.html')
