from django.shortcuts import render,redirect
from django.views.generic import View,TemplateView,FormView,ListView,CreateView,UpdateView
from django.urls import reverse_lazy
from .forms import TodoForm
from .models import Reminder
from django.contrib import messages
# Create your views here.

class HomeView(TemplateView):
    # def get(self,request):
    #     return render (request,'index.html')
    template_name="index.html"
    


class TodoListView(ListView):
    # def get(self,request):
    #     data=Reminder.objects.all()
    #     return render (request,'TodoListView.html',{'data':data})
    
    template_name='TodoListView.html'
    queryset=Reminder.objects.all()
    context_object_name='data'

 
    
# class AddToDolistView(View):
#     def get(self,request):
#         form=TodoForm()
#         return render(request,'addtodo.html',{'form':form})

#     # template_name="addtodo.html"
#     # form_class=TodoForm

#     def post(self,request):
#         form_data=TodoForm(data=request.POST,files=request.FILES)
#         if form_data.is_valid():
#             form_data.save()
#             messages.success(request,"Todo Addedd successfully!!")
#             return redirect('list')
#         messages.error(request,"To do Add Failed")
#         return render(request,'addtodo.html',{'form':form_data})

class AddToDolistView(CreateView):
    template_name="addtodo.html"
    form_class=TodoForm
    success_url=reverse_lazy('list')
    

class DeleteTodoList(View):
    def get(self,request,**kwargs):
        Tid=kwargs.get('id')
        Todo=Reminder.objects.get(id=Tid)
        Todo.delete()
        messages.success(request,"Todo Removed successfully!")
        return redirect('list')
    

# class EditTodoList(View):
#     def get(self,request,**kwargs):
#         T_id=kwargs.get('id')
#         todo=Reminder.objects.get(id=T_id)
#         form=TodoForm(instance=todo)
#         return render(request,'Edit_todo.html',{'form':form})
#     def post(self,request,**kwargs):
#         T_id=kwargs.get('id')
#         todo=Reminder.objects.get(id=T_id)
#         form_data=TodoForm(request.POST,files=request.FILES,instance=todo)
#         if form_data.is_valid():
#             form_data.save()
#             return redirect('list')
#         return render(request,'Edit_todo.html',{'form':form_data})



class EditTodoList(UpdateView):
    template_name='Edit_todo.html'
    form_class=TodoForm
    pk_url_kwarg='id'
    queryset=Reminder.objects.all()
    success_url=reverse_lazy('list')


def Updatestatus(request,**kwargs):
    tid=kwargs.get('id')
    todo=Reminder.objects.get(id=tid)
    todo.status="Done"
    todo.save()
    return redirect('list')

        

        
       
