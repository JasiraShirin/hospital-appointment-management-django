from django.urls import path
from . import views


urlpatterns = [
    path('hh',views.index,name='index'),
    path('contact',views.contact,name='contact'),
    path('blog',views.blog,name='blog'),
    path('blog/<slug:slug>',views.blog,name='article'),
    path('doctors',views.doctors,name='doctors'),
    path('services',views.services,name='services'),
    path('appointment',views.appointment,name='appointment'),

]