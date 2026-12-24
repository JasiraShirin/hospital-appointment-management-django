from django.db import models

# Create your models here.
class contacts(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    subject=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    message=models.TextField()

    def __str__(self):
        return self.name

class appointments(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    phone=models.CharField(max_length=100)
    doctor=models.ForeignKey('backend.doctor',on_delete=models.CASCADE)
    date=models.DateField()
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return  f"{self.name} - {self.doctor.name}"