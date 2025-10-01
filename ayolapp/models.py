from django.db import models

class Ishberuvchi(models.Model):
    sarlavha = models.CharField(max_length=255)
    manzil = models.CharField(max_length=500)
    tajriba = models.CharField(max_length=500)
    talablar = models.TextField()
    vazifalar = models.TextField()
    maosh = models.CharField(max_length=100)
    ish_vaqti = models.CharField(max_length=100)
    aloqa = models.CharField(max_length=100)

    def __str__(self):
        return self.sarlavha

from django.db import models


class Ishchi(models.Model):
    ism = models.CharField(max_length=150)
    yosh = models.PositiveIntegerField()
    manzil = models.CharField(max_length=255)
    telefon = models.CharField(max_length=20)
    tajriba = models.CharField(max_length=255, blank=True, null=True)
    mutaxassislik = models.CharField(max_length=255)
    maosh_kutilmoqda = models.CharField(max_length=100)
    ish_vaqti = models.CharField(max_length=100)
    qoshimcha_malumot = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.ism} ({self.mutaxassislik})"
