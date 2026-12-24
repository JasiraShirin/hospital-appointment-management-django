from django.urls import path 
from .import views

urlpatterns = [
    path('',views.register,name='register'),
    path('ll',views.login,name='login'),
    path('oo',views.dashboard,name='dashboard'),
    path('createdoctor',views.createdoctor,name='doctor'),
    path('viewdoctors',views.viewdoctors,name='viewdoctors'),
    path('edit/<int:id>',views.edit,name='edit'),
    path('delete/<int:id>',views.delete,name='delete'),
    path('doctordetailsfull/<int:id>',views.doctorfulldetails,name='doctordetailsfull'),
    path('list',views.list,name='list'),
    path('logout',views.logout,name='logout'),
    path('appointments',views.appointment_list,name='appointments')

    
    


]
