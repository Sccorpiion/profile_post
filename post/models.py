import uuid

from django.contrib.auth.models import User
from django.db import models
from django.utils.text import slugify


# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length=20)
    slug = models.SlugField(max_length=20, unique=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-title']


class Post(models.Model):
    title = models.CharField(max_length=50)
    body = models.TextField()
    category = models.ManyToManyField('Category')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    created = models.DateTimeField(auto_now_add=True)

    id = models.CharField(max_length=100, default=uuid.uuid4, primary_key=True, unique=True, editable=False)

    def __str__(self):
        return f"{self.title} by {self.author.username}"

    class Meta:
        ordering = ['-created']

