from django import forms
from django.core import validators
from .models import Empleado

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['nombre', 'email', 'telefono']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
        }

    nombre = forms.CharField(
        max_length=100,
        validators=[
            validators.MinLengthValidator(2)],
        widget = forms.TextInput(attrs={'class': 'form-control', 
                                     'placeholder': 'Ingrese el nombre del empleado'})
    )

    # def clean_email(self):
    #     email = self.cleaned_data.get('email')
    #     if Empleado.objects.filter(email=email).exists():
    #         raise forms.ValidationError("Este correo electrónico ya está registrado.")
    #     return email