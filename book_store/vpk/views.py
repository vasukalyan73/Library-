from django.shortcuts import render

# Create your views here.
def kalyan(request):
    return render(request,'form/form.html',{'name':"vasukalyan"})
