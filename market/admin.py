from django.contrib import admin
from django.contrib import admin
from .models import FARMERPROFILE, BUYERPROFILE, PRODUCT, ORDER, REVIEW,PAYMENT

# Register your models here.
admin.site.register(FARMERPROFILE)
admin.site.register(BUYERPROFILE)
admin.site.register(PRODUCT)
admin.site.register(ORDER)
admin.site.register(REVIEW)
admin.site.register(PAYMENT)