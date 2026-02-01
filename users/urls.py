from django.urls import path
from users import views

urlpatterns = [
    path('profile_view/', views.profile_view, name='profile_view'),
    path('profile/edit/', views.profile_edit_view, name='profile_edit'),

    # Основной список пользователей
    path('', views.users_list, name='users_list'),


    # Детальная страница
    path('<str:username>/', views.user_detail, name='user_detail'),
]


# from django.urls import path
#
# from users import views
#
# urlpatterns = [
#     path('profile_view/', views.profile_view, name='profile_view'),
#     path('profile/edit/', views.profile_edit_view, name='profile_edit'),
#
#     # Список пользователей
#     path('get/', views.get_users, name='get_users'),
#     path('search/', views.user_search, name='user_search'),
#     path('', views.users_list, name='users_list'),
#     path('<str:username>/', views.user_detail, name='user_detail'),
#
#




