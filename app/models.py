from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Shifokor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    mutaxassislik = models.CharField(max_length=255)
    telefon = models.CharField(max_length=255)
    ish_vaqti_boshlanish = models.TimeField()
    ish_vaqti_tugash = models.TimeField()
    tavsif = models.TextField(blank=True, null=True)
    rasmi = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.mutaxassislik})"


class Bemor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    telefon = models.CharField(max_length=20)
    tugilgan_sana = models.DateField()
    jinsi = models.CharField(max_length=10, choices=[('Erkak', 'Erkak'), ('Ayol', 'Ayol')])
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def yoshi(self):
        """Bemor yoshini avtomatik hisoblaydi"""
        from datetime import date
        today = date.today()
        return today.year - self.tugilgan_sana.year - (
            (today.month, today.day) < (self.tugilgan_sana.month, self.tugilgan_sana.day)
        )


class Navbat(models.Model):
    DURMI = [
        ('kutilmoqda', 'Kutilmoqda'),
        ('tasdiqlangan', 'Tasdiqlangan'),
        ('bajarilgan', 'Bajarilgan'),
        ('bekor_qilingan', 'Bekor qilingan'),
    ]
    
    bemor = models.ForeignKey(Bemor, on_delete=models.CASCADE)
    shifokor = models.ForeignKey(Shifokor, on_delete=models.CASCADE)
    sana = models.DateField()
    vaqt = models.TimeField()
    holat = models.CharField(max_length=20, choices=DURMI, default='kutilmoqda')
    sabab = models.TextField(blank=True, null=True)
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['shifokor', 'sana', 'vaqt']
        ordering = ['sana', 'vaqt']
    
    def __str__(self):
        return f"{self.bemor} - {self.shifokor} ({self.sana} {self.vaqt})"


class ShifokorKunlikIshVaqti(models.Model):
    shifokor = models.ForeignKey(Shifokor, on_delete=models.CASCADE)
    sana = models.DateField()
    boshlanish_vaqti = models.TimeField()
    tugash_vaqti = models.TimeField()
    tanaffus_boshlanish = models.TimeField(blank=True, null=True)
    tanaffus_tugash = models.TimeField(blank=True, null=True)
    band_vaqtlar = models.TextField(blank=True, null=True)  
    
    class Meta:
        unique_together = ['shifokor', 'sana']
    
    def __str__(self):
        return f"{self.shifokor} - {self.sana}"


class ShifokorBahosi(models.Model):
    bemor = models.ForeignKey(Bemor, on_delete=models.CASCADE)
    shifokor = models.ForeignKey(Shifokor, on_delete=models.CASCADE)
    baho = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    sharh = models.TextField(blank=True, null=True)
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['bemor', 'shifokor']
    
    def __str__(self):
        return f"{self.bemor} - {self.shifokor}: {self.baho}"


class ShifokorStatistika(models.Model):
    shifokor = models.ForeignKey(Shifokor, on_delete=models.CASCADE)
    sana = models.DateField()
    qabul_qilingan_bemorlar_soni = models.PositiveIntegerField(default=0)
    orta_baho = models.FloatField(default=0.0)

    class Meta:
        unique_together = ['shifokor', 'sana']

    def __str__(self):
        return f"{self.shifokor} - {self.sana}: {self.qabul_qilingan_bemorlar_soni} bemor"

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    doctor = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    type = models.CharField(max_length=20, choices=[('offline', "Shaxsiy ko'rik"), ('online', 'Onlayn maslahat')])
    message = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.date} {self.time}"
