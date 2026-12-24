from django.db import models

# Create your models here.
class userdata(models.Model):
   name=models.CharField(max_length=100)
   email=models.EmailField(max_length=100)
   password=models.CharField(max_length=128)
    
   def __str__(self):
     return self.name
   
class doctor(models.Model):
   name=models.CharField(max_length=100)
   specialization=models.CharField(max_length=100)
   email=models.EmailField(max_length=100)
   phone=models.CharField(max_length=100)
   address=models.CharField(max_length=100)
   available_daysandtime=models.TextField(max_length=100)
   biography=models.TextField(max_length=100)
   education=models.TextField(max_length=100)
   image=models.ImageField(upload_to='doctors/')

   def __str__(self):
        return self.name

