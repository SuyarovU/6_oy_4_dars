from django.contrib import admin
from . import models

# Register your models here.
@admin.register(models.Talaba)
class TalabaAdmin(admin.ModelAdmin):
    list_display = ('id', 'ismi', 'yoshi')
  