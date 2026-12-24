from django.shortcuts import render, redirect
from django.http import Http404
from django.core.exceptions import ValidationError
from backend.models import doctor
from .models import contacts,appointments
from .articles import ARTICLES, get_article

# Create your views here.
def index(request):
    return render(request,'frontend/index.html',{
        'doctors': doctor.objects.all().order_by('name'),
        'articles': ARTICLES,
    })


def doctors(request):
    doctors = doctor.objects.all()
    return render(request,'frontend/doctors.html',{'doctors':doctors})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        contacts.objects.create(name=name,email=email,subject=subject,phone=phone,message=message)
        return render(request,'frontend/contact.html',{'msg':'Your message has been sent successfully!'})
    return render(request,'frontend/contact.html')


def blog(request, slug=None):
    if slug is None:
        return redirect('article', slug=ARTICLES[0]['slug'])
    article = get_article(slug)
    if article is None:
        raise Http404("Article not found")
    i = ARTICLES.index(article)
    return render(request,'frontend/blog-single.html',{
        'article': article,
        'articles': ARTICLES,
        'prev_article': ARTICLES[i-1] if i > 0 else None,
        'next_article': ARTICLES[i+1] if i < len(ARTICLES)-1 else None,
    })


def services(request):
    return render(request,'frontend/service.html')

def appointment(request):
    doctors = doctor.objects.all().order_by('name')
    ctx = {'doctors': doctors}
    if request.method == 'POST':
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        doctor_id = request.POST.get("doctor")
        date = request.POST.get("date", "").strip()
        message = request.POST.get("message", "").strip()

        doctor_instance = doctors.filter(id=doctor_id).first() if doctor_id else None
        if not (name and email and phone and date) or doctor_instance is None:
            ctx['error'] = 'Please fill in all fields and choose a doctor.'
            return render(request, 'frontend/appointment.html', ctx)
        try:
            appointments.objects.create(name=name, email=email, phone=phone,
                                        doctor=doctor_instance, date=date, message=message)
        except (ValidationError, ValueError):
            ctx['error'] = 'Please choose a valid date.'
            return render(request, 'frontend/appointment.html', ctx)
        ctx['msg'] = 'Your appointment has been booked successfully!'
    return render(request, 'frontend/appointment.html', ctx)
