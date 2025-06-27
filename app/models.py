from django.db import models

class Program(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    age_group = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name

# models.py
from django.db import models

class Enrollment(models.Model):
    GENDER_CHOICES = [
        ('male', 'Erkak'),
        ('female', 'Ayol'),
    ]
    
    father_name = models.CharField(max_length=100, verbose_name="Ota ismi")
    mother_name = models.CharField(max_length=100, verbose_name="Ona ismi")
    child_gender = models.CharField(max_length=10, choices=GENDER_CHOICES, verbose_name="Bolaning jinsi")
    child_age = models.PositiveIntegerField(verbose_name="Bolaning yoshi")
    child_dob = models.DateField(verbose_name="Tug'ilgan sanasi")
    address = models.TextField(verbose_name="Manzil")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqami")
    program = models.ForeignKey(Program, on_delete=models.SET_NULL, null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, null=True, blank=True, verbose_name="Foydalanuvchi agenti")  # Yangi maydon
    created_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.father_name} - {self.phone}"
    
    def get_child_gender_display(self):
        return dict(self.GENDER_CHOICES).get(self.child_gender, self.child_gender)
    

class Visit(models.Model):
    ip_address = models.GenericIPAddressField()
    user_agent = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Visit from {self.ip_address} at {self.created_at}"