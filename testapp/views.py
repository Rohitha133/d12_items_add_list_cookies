from django.shortcuts import render
from testapp.forms import AddItemForm
def home_view(request):
    return render(request,'testapp/home.html')

def additem_view(request):
    form=AddItemForm()
    resp=render(request,'testapp/additem.html',{'form':form})
    if request.method=='POST':
        form=AddItemForm(request.POST)
        if form.is_valid():
            name=form.cleaned_data['itemname']
            qty=form.cleaned_data['qty']
            resp.set_cookie(name,qty)
            print(request.COOKIES)
    return resp

def disp_view(request):
    return render(request,'testapp/dispitems.html')