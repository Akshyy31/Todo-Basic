from django.urls import path
from .views import *


urlpatterns=[
    path('list',TodoListView.as_view(),name='list'),
    path('add',AddToDolistView.as_view(),name='add'),
    path('delete/<int:id>',DeleteTodoList.as_view(),name='del'),
    path('edit/<int:id>',EditTodoList.as_view(),name='edit'),
    path('updatestatus/<int:id>',Updatestatus,name='upstatus')
]