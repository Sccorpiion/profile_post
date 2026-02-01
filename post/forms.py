from django.forms import ModelForm
from django import forms

from .models import Post

class PostCreateForm(ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'body', 'category']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите заголовок поста'
            }),
            'body': forms.Textarea(attrs={
                'rows': 10,
                'class': 'form-control',
                'placeholder': 'Напишите содержание поста здесь...'
            }),
            'category': forms.CheckboxSelectMultiple()}
        labels = {
            'title': 'Заголовок',
            'body': 'Содержание',
            'category': 'Категории'
        }


class PostEditForm(ModelForm):
    class Meta:
        model = Post
        fields = ['body', 'category']
        labels = {
            'body': ''
        }

        widgets = {
            'body': forms.Textarea(attrs={'rows':3, 'class': 'font1 text-4xl'}),
            'category': forms.CheckboxSelectMultiple()
        }