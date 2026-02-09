from django.contrib import admin

# Register your models here.

from .models import shop,product,Category,student,profile,carsmarket,Comment,new,grand


admin.site.register(shop)
admin.site.register(product)
admin.site.register(Category)
admin.site.register(student)
admin.site.register(profile)
admin.site.register(carsmarket)
admin.site.register(Comment)
admin.site.register(new)
admin.site.register(grand)






