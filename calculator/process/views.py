from django.shortcuts import render
from process.forms import *
# Create your views here.
def cal_homepage(request):
    form = calform()
    cal = request.POST.get('cal')
    res = eval(str(cal))
    return render(request,'test/index.html',{'form':form,'res':res})