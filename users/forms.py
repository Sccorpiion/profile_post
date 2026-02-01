from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = '__all__'
        exclude = ('user',)
        labels = {
            'realname': 'Name'
        }
        widgets = {
            'image': forms.FileInput(attrs={}),
            'bio': forms.Textarea(attrs={'rows': 3})
        }


