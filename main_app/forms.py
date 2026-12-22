from django import forms
from .models import Zaid

class ZaidForm(forms.ModelForm):
    class Meta:
        model = Zaid
        fields = ['name','zaid_image','is_public']
        