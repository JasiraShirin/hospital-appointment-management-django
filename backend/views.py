# from urllib import request

from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.hashers import make_password, check_password, identify_hasher
from .models import userdata,doctor
from frontend.models import contacts,appointments

def password_matches(user, raw_password):
   """Check a password against the stored hash.

   Accounts created before passwords were hashed still hold plain text; they
   are accepted once and upgraded to a hash on the spot.
   """
   if not raw_password:
      return False
   try:
      identify_hasher(user.password)
   except ValueError:
      if user.password == raw_password:
         user.password = make_password(raw_password)
         user.save(update_fields=['password'])
         return True
      return False
   return check_password(raw_password, user.password)


# Create your views here.
def register(request):
    if request.method == 'POST':
     name = request.POST.get("name")
     email= request.POST.get("email")
     password = request.POST.get("password")

     if userdata.objects.filter(name=name).exists():
      return render(request,'register.html', {'error' : 'username already taken! Please choose another one.'})
     
     userdata.objects.create(name=name,email=email,password=make_password(password))

     return render(request,'login.html',{'msg' : 'Registration successful! Please login'})
    return render(request,'register.html')


def login(request):   
   if request.method == 'POST':
       name = request.POST.get("name")
       password = request.POST.get("password")

       users = userdata.objects.filter(name=name).first()
       if users is not None and password_matches(users, password):
           request.session['user_id'] = users.id
           request.session['user_name'] = users.name
           request.session['user_email'] = users.email
           return redirect('dashboard')
       return render(request,'login.html',{'error' : 'Invalid username or password! Please try again.'})
   return render(request,'login.html')

def logout(request):
   request.session.flush()
   return redirect('login')   
  
def dashboard(request):
   if 'user_id' not in request.session:
      return redirect('login')
   user_name = request.session.get('user_name')
   return render(request,'dashboard.html',{
      'user':user_name,
      'doctor_count':doctor.objects.count(),
      'appointment_count':appointments.objects.count(),
      'enquiry_count':contacts.objects.count(),
   })


def createdoctor(request):
   if 'user_id' not in request.session:
      return redirect('login')
   if request.method == 'POST':
      name = request.POST.get("name")
      specialization = request.POST.get("specialization")
      email = request.POST.get("email")
      phone = request.POST.get("phone")
      address = request.POST.get("address")
      available_daysandtime= request.POST.get("available_daysandtime")
      biography = request.POST.get("biography")
      education = request.POST.get("education")
      image = request.FILES.get("image")

      doctor.objects.create(
         name=name,
         specialization=specialization,
         email=email,
         phone=phone,
         address=address,
         available_daysandtime=available_daysandtime,
         biography=biography,
         education=education,
         image=image
      )
      return redirect('viewdoctors')
      
   return render(request,'doctordetails.html')

def viewdoctors(request):
   if 'user_id' not in request.session:
      return redirect('login')
   doctors = doctor.objects.all().order_by('-id')
   return render(request,'viewdoctors.html',{'doctors':doctors})

def edit(request,id):
   if 'user_id' not in request.session:
      return redirect('login')
   lis=get_object_or_404(doctor,id=id)
   if request.method == 'POST':
      lis.name = request.POST.get("name")
      lis.specialization = request.POST.get("specialization")
      lis.email = request.POST.get("email")
      lis.phone = request.POST.get("phone")
      lis.address = request.POST.get("address")
      lis.available_daysandtime= request.POST.get("available_daysandtime")
      lis.biography = request.POST.get("biography")
      lis.education = request.POST.get("education")
      if 'image' in request.FILES:
         lis.image = request.FILES.get("image")

      lis.save()
      return redirect('viewdoctors')
   return render(request,'edit.html',{'lis':lis}) 

def delete(request,id):
   if 'user_id' not in request.session:
      return redirect('login')
   lis=get_object_or_404(doctor,id=id)
   lis.delete()
   return redirect('viewdoctors') 

def doctorfulldetails(request,id):
   if 'user_id' not in request.session:
      return redirect('login')
   liss=get_object_or_404(doctor,id=id)
   return render(request,'doctorfulldetails.html',{'liss':liss})

def list(request):
   if 'user_id' not in request.session:
      return redirect('login')   
   contacts_list = contacts.objects.all()
   return render(request,'list.html',{'contacts':contacts_list})


def appointment_list(request):
   if 'user_id' not in request.session:
      return redirect('login')
   items = appointments.objects.select_related('doctor').order_by('-created_at')
   return render(request,'appointments.html',{'appointments':items})
