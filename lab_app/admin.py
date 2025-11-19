from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(User)
admin.site.register(Cohort)
admin.site.register(Module)
admin.site.register(Booking)
admin.site.register(Room)
