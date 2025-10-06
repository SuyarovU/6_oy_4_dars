from django.db import models

# Create your models here.
class Talaba(models.Model):
    ismi = models.CharField(max_length=100)
    yoshi = models.IntegerField()
    kursi = models.IntegerField()
    guruhi = models.CharField(max_length=50)
    universiteti = models.TextField(null=False)


