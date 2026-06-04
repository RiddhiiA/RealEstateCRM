from django import forms
from .models import Property

class AddnewProperty(forms.ModelForm):
    class Meta:
        model = Property

        fields = [
            'title',
            'description',
            'price',
            'state',
            'city',
            'image'
        ]