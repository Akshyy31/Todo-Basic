from django.shortcuts import render,redirect
from django.views.generic import TemplateView,FormView,CreateView
from django.contrib.auth.forms import UserCreationForm
from .forms import RegForm,LogForm
from django.urls import reverse_lazy
from django.contrib.auth import authenticate
from django.contrib import messages
# Create your views here.

class LoginView(FormView):
    template_name='login.html'
    form_class=LogForm
    def post(self,request):
        form_data=LogForm(data=request.POST)
        if form_data.is_valid():
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                messages.success(request,"login Successful")
                return redirect('list')
            else:
                messages.warning(request,"Inavalid username/password")
                return redirect('log')
        return render(request,'login.html',{"form":form_data})


class RegView(CreateView):
    template_name='reg.html'
    # form_class=UserCreationForm
    form_class=RegForm
    success_url=reverse_lazy('log')


