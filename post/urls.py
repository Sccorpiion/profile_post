from django.urls import path

from post import views

urlpatterns = [
    path('', views.index, name='index'),

    # Главная страница с постами
    path('posts/', views.post_view, name='home'),  # Все посты

    # Посты по категории
    path('category/<slug:category_slug>/', views.post_view, name='category_posts'),

    # ВАЖНО: Более специфичный URL должен быть ВЫШЕ
    path('post/create/', views.post_create_view, name='post_create'),
    path('post/<str:pk>/edit/', views.post_edit_view, name='post_edit'),
    path('post/<str:pk>/', views.post_page_view, name='post_page'),
]