from django.contrib.auth.models import User
from django.db import models
from django.templatetags.static import static

# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='avatars/avatar_default.svg', upload_to='avatars/')
    realname = models.CharField(max_length=20, null=True, blank=True, verbose_name='Настоящее имя')
    email = models.EmailField(unique=True, null=True, verbose_name='Электронная почта')
    bio = models.TextField(null=True, blank=True, verbose_name='Биография')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return str(self.user)

    @property
    def avatar(self):
        """URL аватара пользователя"""
        return self.image.url

    @property
    def name(self):
        if self.realname:
            name = self.realname
        else:
            name = self.user.username
        return name