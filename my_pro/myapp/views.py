from django.shortcuts import render,HttpResponse
# Create your views here.

def home(request):
    # return HttpResponse("Welcome to django")
    return render(request,"home.html")

def addition(request):
    if request.method=="POST":
        n1=request.POST["num1"]
        n2=request.POST["num2"]
        
        result=int(n1)+int(n2)
        
        return HttpResponse("Addition=%d"%result)
    else:
        return HttpResponse("Failed")


def about(request):
    # return HttpResponse("Welcome about page")
    return render(request,"about.html")

def gallery(request):
    return HttpResponse("welcome gallery")