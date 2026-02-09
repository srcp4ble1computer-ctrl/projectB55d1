from django.shortcuts import render,redirect    #.--look-------here----#
from django.http import HttpResponse
# Create your views here.

from .models import shop,product,Category,student,carsmarket,profile,Comment,new

from django.contrib.auth.models import User,auth

from home.forms import productForm,shopForm,studentForm,profileForm,commentForm

from django.contrib.auth.decorators import login_required

from .serializers import ProductSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view,parser_classes
from rest_framework.parsers import MultiPartParser,FormParser

# {this code for when you create __ api login __
from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes,parser_classes

from rest_framework.authtoken.models import Token
from rest_framework import status
 #_____________________________ }  

from django.core.cache import cache # save cheyyanulla cache 

def homefn(request):
    if request.user.username:
      
      m=request.session.get("theme","light")       
      c=Category.objects.all()

      if cache.get('data'):
         f=cache.get('data')
         print('data from cache')
      else:
              
         f=product.objects.all()
         cache.set('data',f)
         print('data from db')

    # x="iphone"
    # product.objects.create(name=x,price=35.5,)
      
    #   r= render(request,'home.html',{'ptp':f,'cat':c})
    #   r.set_cookie("abc","arjun")
    #   return r
             
      return render(request,'home.html',{'ptp':f,'cat':c,'mode':m})#
  
    else:
        return redirect('/login')

def setcookiefn(request):
    m=request.COOKIES.get("theme","light")
    if m=='light':
        m='dark'
        
    else:
        m='light'
    
    r= redirect('/home')
    r.set_cookie('theme',m)
    return r

def setsessionfn(request):
    m=request.session.get("theme","light")
    if m=='light':
        m='dark'
        
    else:
        m='light'
    
    request.session['theme']=m
    return redirect('/home')

import time
from .tasks import *   

def xyz():
    time.sleep(10)
    print('hello')


@login_required(login_url='/login')
def about(request):
    
    # xyz()
    add.delay(4,5 )
    mul.delay(3,8 )
      
    a=shop.objects.all()
    return render(request,'about.html',{'xyz':a}) 
    
    
        
 
@login_required(login_url='/login')
def profile(request): 
    x=product.objects.filter(us=request.user)  
    return render(request,"profile.html",{'pro':x})


def contact(request):
     x=carsmarket.objects.all()
     n=new.objects.all()
     return render(request,"contact.html",{'cmk':x,'abc':n})
 
def videosfn(requset):
    n=new.objects.all()
    return render(requset,"videos.html",{'aaa':n})

#    ............................................................... 
# ithu save cheyyan veandi edit cheyyunnu : ithu first edit product function 

# def viewproductfn(request,pid): 
#     x=shop.objects.get(id=pid)
#     f=commentForm()
    # a=request.COOKIES.get("abc","hiii")
    # print=(a)
    
    # return render(request,'viewproduct.html',{'pro':x,'new':f})
    
# ........................................#  main code  of viewproduct

# def viewproductfn(request,pid): 
#     if request.method=='POST':
#         f=commentForm(request.POST)
#         if f.id_valid():
#             a=f.save(commit=False)
#             a.us=request.user
#             x=product.objects.get(id=pid)
#             a.post=x
#             a.save()
#             return redirect('/home')
        
#         else:            
#             x=product.objects.get(id=pid)      
              
#             if request.user.id==x.us.id:      
#                 f=commentForm()
#                 c=Comment.objects.filter(post=pid)
#                 return render(request,'viewproduct.html',{'pro':x,'new':f,'cm':c})
            
#             else:
#                 return HttpResponse(" error 404 ....!!! ")
                
        
        
        #................................................................
         
        #<<<<<<<<<<<<     ithu chatgpt code annu     >>>>>>>>>>>>>  1 change with modified to 2
        
        
# from django.shortcuts import render, redirect, get_object_or_404

# def viewproductfn(request, pid):
#         x = get_object_or_404(product, id=pid)
#         c = Comment.objects.filter(post=x)

#         if request.method == 'POST':
#             f = commentForm(request.POST)
#             if f.is_valid():
#                 a = f.save(commit=False)
#                 a.us = request.user
#                 a.post = x
#                 a.save()
#                 return redirect('/home')
#         else:
#             f = commentForm()

#         return render(request, 'viewproduct.html', {
#             'pro': x,
#             'new': f,
#             'cm': c
#         })
        
        # ..........................................................#  2
        
from django.shortcuts import render, redirect, get_object_or_404

def viewproductfn(request, pid):
    x = get_object_or_404(product, id=pid)
    c = Comment.objects.filter(post=x)

    if request.method == 'POST':
        f = commentForm(request.POST)
        if f.is_valid():
            a = f.save(commit=False)
            a.us = request.user
            a.post = x
            a.save()
            return redirect('/home')
    else:
        f = commentForm()
        
    if request.user.id == x.us.id:
            
        return render(request, 'viewproduct.html', {
            'pro': x,
            'new': f,
            'cm': c
        })
    else:
        return HttpResponse("  error    404.....!!  ")    
        
        
    # ...............................................................
    
def deleteproductfn(request,pid):     #.....................delete...........
     x=product.objects.get(id=pid)
    #  print(f"deleting product: {x.name}") ithu db browseril delete ayittundo enne check cheyyanannu 
     if request.user.id == x.us.id:
        x.delete()
        return redirect('/home') 
    
     else:
         return HttpResponse("   error   404.........! new  ")




def viewcategoryfn(request,pid):
    p=product.objects.filter(ctry=pid)
    return render(request,'viewcategory.html',{'new':p})

def formpagefn(request):
    return render(request,'formpage.html')

def addnumfn(request):
    a=request.GET['num1']
    b=request.GET['num2']
    c=int(a)+int(b)
    return render(request,'addnum.html',{'r':c})

def registerfn(request):
    if request.method=='POST':
        u=request.POST['uname']
        f=request.POST['fname']
        l=request.POST['lname']
        e=request.POST['em']
        p1=request.POST['psw1']
        p2=request.POST['psw2']
    
        if p1==p2:
       
            if User.objects.filter(username=u).exists():
                return render(request,'register.html',{'er':"username already exists "})
        
            elif User.objects.filter(email=e).exists():
                return render(request,'register.html',{'er':"email already exists "})
        
            else:
                User.objects.create_user(username=u,email=e,first_name=f,last_name=l,password=p1)
                return redirect('/login')
                # return HttpResponse(" user created ")
       
        else:
            return render(request,'register.html',{'er':"password not matching"})
    else:
        return render(request,'register.html')
    
    
# You’re seeing this error because you have DEBUG = True in your Django settings file. Change that to False, and Django will display a standard 404 page
        
    
# def adduserfn(request):
#     u=request.POST['uname']
#     f=request.POST['fname']
#     l=request.POST['lname']
#     e=request.POST['em']
#     p1=request.POST['psw1']
#     p2=request.POST['psw2']
    
#     # print(u,"hi hello")
#     # User.objects.create(username="akhil123",email="akhil@gmail.com",first_name="akhil",last_name="das",password="akhil123")
#     if p1==p2:
        
#         if User.objects.filter(username=u).exists():
#             return render(request,'register.html',{'er':"username already exists "})
        
#         elif User.objects.filter(email=e).exists():
#              return render(request,'register.html',{'er':"email already exists "})
        
#         else:
#            User.objects.create_user(username=u,email=e,first_name=f,last_name=l,password=p1)
#            return HttpResponse(" user created ")
       
#     else:
#         return render(request,'register.html',{'er':"password not matching"})
    
    # return HttpResponse({u,f,l,e,p1,p2})
    # def loginfn(request) :
    

def loginfn(request):
    if request.method=='POST':
         u=request.POST['uname'] #aslum
         p1=request.POST['psw1'] #aslum123
         
         x=auth.authenticate(username=u,password=p1)
         
         if x:
             auth.login(request,x)
             return redirect('/home')
             
             # return render(request,'home.html')
            
         else:
             return render(request,'login.html',{'er':"invalid username or password"})
         
        #  return HttpResponse(x)
        #  return HttpResponse({u,p1})
     
    else:
        return render(request,'login.html')
    
    
def logoutfn(request):                   #  this logout function 
    auth.logout(request)  
    return redirect('/login')  

def addproductfn(request):
    
    if request.method=='POST':
        #a=request.POST('uname')
        
       f=productForm(request.POST,request.FILES)
       if f.is_valid():
           x=f.save(commit=False)
           x.us=request.user
           x.save()
           return redirect('/home')
        #    return render(request,'addproduct.html',{'fm':f})
                             
    
    else:
        f=productForm()
        return render(request,'addproduct.html',{'ff':f})
    
def editproductfn(request,pid):
    
    if request.method=='POST':
        x=product.objects.get(id=pid)
        f=productForm(request.POST,request.FILES,instance=x)
        if f.is_valid():
           f.save()
           return redirect('/home')
    
    else:
        x=product.objects.get(id=pid)
        f=productForm(instance=x)
        return render(request,'editproduct.html',{'ff':f})
    
def addstudentfn(request) :
    if request.method=='POST':
        # pass
        x=studentForm(request.POST,request.FILES)
        if x.is_valid():
            x.save()
            return redirect('/home')
    else:
        f=studentForm
        return render(request,'addstudent.html',{'form':f})
    
def addshopfn(request)  :
    if request.method=='POST' :
        pass
    else:
        f=shopForm()
        return render(request,'addshop.html',{'newform':f})
        

def studentfn(request) :
    x=student.objects.all()
    return render(request,"student.html",{"students":x})
    
def editstudentfn(request,pid):
      if request.method=='POST':
        #   pass
        x=student.objects.get(id=pid)
        f=studentForm(request.POST,request.FILES,instance=x)
        if f.is_valid():
            f.save()
            return redirect('/student')
    
      else:
          x=student.objects.get(id=pid)  # student data form il nalkkan pid ubayogikunnu 
          f=studentForm(instance=x) # stusdent form screen il kannikkan 
          return render(request,'editstudent.html',{'form':f})


def deletestudentfn(request,pid):
    x=student.objects.get(id=pid)
    x.delete()
    return redirect('/student')


def addprofilefn(requset):
    if requset.method=='POST':
        
       f=profileForm(requset.POST,requset.FILES)
       if f.is_valid():
           x=f.save(commit=False)
           x.us=requset.user
           x.save()
           return redirect('/profile')
       
   
    else:
        f=profileForm
        return render(requset,"addprofile.html",{'pf':f})
    
    
def newfn(request):
    return render(request,"newfn.html")

def newfn2(request):
    return render(request,"newfn2.html")

# from .serializers import ProductSerializer                  # serializers imported
# from rest_framework.response import Response
# from rest_framework.decorators import api_view 


@api_view(['GET'])
def apiproductfn(request):
    x=product.objects.all()
    y=ProductSerializer(x,many=True)
    return Response(y.data)
    # return HttpResponse(x)
    
@api_view(['GET'])
def apiviewproductsfn(request,p_id):
    x=product.objects.get(id=p_id)
    y=ProductSerializer(x,many=False)
    return Response(y.data)
    
    
#from .models import shop,product,Category,student,carsmarket
    
from .serializers import CarsmarketSerializer                 # serializers imported

 # path('myapiviewproducts/',myapiviewproductsfn),

@api_view(['GET'])    
def myapiviewproductsfn(request):       
    x=carsmarket.objects.all()
    y=CarsmarketSerializer(x,many=True)
    return Response(y.data)
    
@api_view(['POST'])     #  add products function 
@parser_classes([MultiPartParser, FormParser])  
def mobileapiaddproductsfn(request)  :
    x=CarsmarketSerializer(data=request.data)
    if x.is_valid():
        x.save()
        return Response(x.data)
    
@api_view(['PUT'])    
@parser_classes([MultiPartParser, FormParser]) 
def apieditproductfn(request,pid):   
    x=carsmarket.objects.get(id=pid)
    x=CarsmarketSerializer(data=request.data,instance=x)
    if x.is_valid():
        x.save()
        return Response(x.data)
   

@api_view(['delete'])    
def apideleteproductfn(request,pid):   
    x=carsmarket.objects.get(id=pid)
    x.delete
    return Response('Done')

@api_view(['post'])   
@permission_classes([AllowAny])
def apiloginfn(request):
     u=request.data.get('username')
     p1=request.data.get('password')
     us=auth.authenticate(username=u,password=p1)

     if us:
        token, _ = Token.objects.get_or_create(user=us)
        return Response({'token': token.key, 'username' : us.username})

     else:
        return Response({'error': 'Invalid Credentials'},
                         status=status.HTTP_401_UNAUTHORIZED)
     

@api_view(['POST'])
@permission_classes([AllowAny])
def apiregisterfn(request):
    u= request.data.get('username')
    p1=request.data.get('password')

    if User.objects.filter(username=u).exists():
        return Response({'error': "username taken"},
                        status=status.HTTP_400_BAD_REQUEST)
    us=User.objects.create_user(username=u,password=p1)
    token, _ = Token.objects.get_or_create(user=us)
    return Response({'token':token.key, 'username': us.username})

# ..............................................>>>>>>>>>>>>>>>>>look here

def  userprofilefn(request,uid):
     u=User.objects.get(id=uid)
     x=product.objects.filter(us=uid)

     return render(request,'userprofile.html',{'us':u,'pro':x}) 
 

def editalreadyprofilefn(request):
    if  request.method=="POST":
        pass
    else:
        x=profile.objects.get(us=request.user)
        f=profileForm(instance=x)
        return render(request,"editprofile.html",{'fm':f})
                                 
     

     

