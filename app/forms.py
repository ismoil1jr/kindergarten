from django import forms
from .models import Enrollment, Program

class EnrollmentForm(forms.ModelForm):
    # Agar modelda yosh uchun PositiveIntegerField bo'lsa,
    # lekin siz HTMLda <select> dan foydalansangiz, quyidagicha yozishingiz mumkin:
    CHILD_AGE_CHOICES = [
        ('', 'Yoshini tanlang'),
        (2, '2 Years'),
        (3, '3 Years'),
        (4, '4 Years'),
        (5, '5 Years'),
    ]
    child_age = forms.ChoiceField(choices=CHILD_AGE_CHOICES, required=True, label="Bolaning yoshi")

    # Agar dastur maydoni Modelda ForeignKey bo'lsa va siz uni <select> qilib ko'rsatmoqchi bo'lsangiz
    # Bu maydon ModelForm tomonidan avtomatik yaratiladi, lekin agar siz unga maxsus label berishni xohlasangiz:
    # program = forms.ModelChoiceField(queryset=Program.objects.all(), required=False, empty_label="Dasturni tanlang", label="Dastur")

    class Meta:
        model = Enrollment
        fields = [
            'father_name',
            'mother_name',
            'child_gender',
            'child_age',
            'child_dob',
            # 'program',  # Agar formaga program maydonini qo'shsangiz
            'address',
            'phone',
        ]
        labels = {
            'father_name': "Otaning ismi",
            'mother_name': "Onaning ismi",
            'child_gender': "Bolaning jinsi",
            'child_dob': "Bolaning tug'ilgan sanasi",
            'address': "Manzil",
            'phone': "Telefon raqami",
            # 'program': "Dastur"
        }
        widgets = {
            'child_dob': forms.DateInput(attrs={'type': 'date'}),
            # Agar sizda email maydoni bo'lsa:
            # 'email': forms.EmailInput(attrs={'placeholder': 'email@example.com'}),
            # 'phone': forms.TextInput(attrs={'placeholder': '+998XXXXXXXXX'}),
        }
