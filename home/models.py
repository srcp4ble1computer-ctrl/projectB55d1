from django.db import models
from django.contrib.auth.models import User,auth
# Create your models here.

class shop(models.Model):
    name=models.CharField(max_length=50)
    price=models.FloatField()
    details=models.TextField()    
    img1=models.ImageField(upload_to='shop', null=True,blank=True)
    img2=models.ImageField(upload_to='shop',null=True,blank=True)
    img3=models.ImageField(upload_to='shop',null=True,blank=True)
    
    def __str__(self):
        return self.name
    
class Category (models.Model):
    name=models.CharField(max_length=35)  
    
    def __str__(self):
        return self.name
    
class product(models.Model):   
    name=models.CharField(max_length=60) 
    price=models.IntegerField()
    details=models.TextField(("details:"))
    img=models.ImageField(upload_to='product',null=True,blank=True)
    ctry=models.ForeignKey(Category,on_delete=models.CASCADE,null=True,blank=True)
    us=models.ForeignKey(User,on_delete=models.CASCADE,default=1)
    
    def __str__(self):
        return self.name
    
    

class student(models.Model):
    name=models.CharField(max_length=60) 
    age=models.IntegerField()
    place=models.TextField()
    img=models.ImageField(upload_to='student',null=True)
    ctry=models.ForeignKey(Category,on_delete=models.CASCADE,null=True,blank=True)
    
    def __str__(self):
        return self.name
    
class profile(models.Model): 
    image=models.ImageField(upload_to='profile_pic') 
    phone=models.CharField(max_length=10)  
    us=models.OneToOneField(User,on_delete=models.CASCADE)
     
    def __str__(self):
         return str(self.us)
     
     
class carsmarket(models.Model):
    name=models.CharField(max_length=100)
    img=models.ImageField(upload_to='carsmarket_pic',null=True)
    description=models.CharField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    
    def __str__(self):
         return str(self.name)
     
class Comment(models.Model):
    cmnt=models.TextField(max_length=300)     
    us=models.ForeignKey(User,on_delete=models.CASCADE)
    post=models.ForeignKey(product,on_delete=models.CASCADE)
    time=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
         return str(self.name)
     
class new (models.Model):
    student=models.ManyToManyField(student)
    c=models.BooleanField()
    email=models.EmailField()
    url=models.URLField()
    date=models.DateField()
    datetime=models.DateTimeField()
    video=models.FileField( upload_to="video")     
    audio=models.FileField( upload_to="audio")     
    
     
     
class grand (models.Model):
    student=models.ManyToManyField(student)
    c=models.BooleanField()
    email=models.EmailField()
    url=models.URLField()
    date=models.DateField()
    datetime=models.DateTimeField()
    video=models.FileField( upload_to="video")     
    audio=models.FileField( upload_to="audio")     
    
     
    # def __str__(self):
    #      return str(self.name)     