"""
URL configuration for projectB55d1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static



from home.views import *
# homefn,profile,about,contact

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',homefn),
    path('profile/',profile),
    path('about/',about),
    path('contact/',contact),
    path('viewproduct/<int:pid>/',viewproductfn),
    path('viewcategory/<int:pid>/',viewcategoryfn),
    
    path('formpage/',formpagefn),
    path('addnum/',addnumfn),
    
    path('register/',registerfn),
    
    # path('adduser/',adduserfn),
    
    path('login/',loginfn),
    path('logout/',logoutfn),
    
    path('addproduct/',addproductfn),
    path('editproduct/<int:pid>/',editproductfn),
    
    path('addstudent/',addstudentfn),

    path('student/',studentfn),
    path('editstudent/<int:pid>/',editstudentfn),
    path('deletestudent/<int:pid>/',deletestudentfn),
    path('addshop/',addshopfn),

    path('deleteproduct/<int:pid>/',deleteproductfn),
    
    path('addprofile/',addprofilefn),
    
    path('setcookie/',setcookiefn),
    
    path('setsession/',setsessionfn),
    
    path('newapi/',newfn),
    path('newapi2/',newfn2),
    
    path('apiproduct/',apiproductfn),
    path('viewapiproducts/<int:p_id>/',apiviewproductsfn),
    path('myapiviewproducts/',myapiviewproductsfn),
    
    path('apiaddproducts/',mobileapiaddproductsfn),
    path('apieditproduct/<int:pid>/',apieditproductfn),
    path('apideleteproduct/<int:pid>/',apideleteproductfn),
    path('apilogin/',apiloginfn),
    path('apiregister/',apiregisterfn),

    path('userprofile/<int:uid>/',userprofilefn),
    path('editprofile/',editalreadyprofilefn),
    path('videospage',videosfn),
    

]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
