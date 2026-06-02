from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['name', 'phone', 'email', 'address', 'comment']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваше имя'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+7 (___) ___-__-__'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Город, улица, дом, квартира', 'rows': 3}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Комментарий к заказу (необязательно)', 'rows': 2}),
        }