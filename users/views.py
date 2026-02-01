import time

from django.contrib import messages
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.urls import reverse

from .forms import ProfileForm
from .models import Profile



@login_required
def profile_view(request):
    """
    ТОЛЬКО профиль текущего пользователя
    """
    user = request.user

    profile = user.profile

    context = {
        'user': user,
        'profile': profile,
    }

    return render(request, 'users/profile.html', context)

@login_required
def profile_edit_view(request):
    form = ProfileForm(instance=request.user.profile)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return redirect('profile_view')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки.')

    # if request.path == reverse('profile_onboarding'):
    #     template = 'a_users/profile_onboarding.html'

    return render(request, 'users/profile_edit.html', {'form': form})


def users_list(request):
    """Основной список пользователей (первая загрузка)"""
    profiles = Profile.objects.select_related('user').order_by('-user__date_joined')

    # Поиск
    query = request.GET.get('q', '').strip()
    if query:
        profiles = profiles.filter(
            Q(user__username__icontains=query) |
            Q(user__email__icontains=query) |
            Q(realname__icontains=query) |
            Q(bio__icontains=query)
        )

    # Пагинация
    paginator = Paginator(profiles, 1)  # 6 пользователей на страницу
    page = request.GET.get('page', 1)  # всегда первая страница при первом запросе

    try:
        profiles_page = paginator.page(page)
    except PageNotAnInteger:
        # Если page не число - показываем первую страницу
        profiles_page = paginator.page(1)
    except EmptyPage:
        # Если page вне диапазона - показываем последнюю страницу
        profiles_page = paginator.page(paginator.num_pages)

    context = {
        'profiles': profiles_page,  # передаем page объект
        'query': query,
        'total_count': paginator.count,
        'page_obj': profiles_page,
    }

    # HTMX запрос
    if request.headers.get('HX-Request'):
        return render(request, 'partials/users_container.html', context)

    # Полная страница
    return render(request, 'users/users_list.html', context)

# def users_list(request):
#     profiles = Profile.objects.select_related('user').all()
#
#     paginator = Paginator(profiles, 6)  # 6 пользователей на страницу
#     profiles_page = paginator.page(1)  # всегда первая страница при первом запросе
#
#     if request.headers.get('HX-Request'):
#         return render(request, 'users/_users_list.html', {'profiles_page': profiles_page})
#
#     return render(request, 'users/users_list.html', {'profiles': profiles, 'profiles_page': profiles_page})



def user_detail(request, username):
    """Простая детальная страница пользователя"""
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)

    return render(request, 'users/user_detail.html', {
        'user': user,
        'profile': profile,
        'is_owner': request.user == user,
    })


# def user_search(request):
#     query = request.GET.get('q', '').strip()
#     profiles = Profile.objects.select_related('user').all()
#
#     if query:
#         # Ищем через связанную модель User (user__username)
#
#         profiles = profiles.filter(
#             Q(user__username__iregex=query) |  # <-- user__username
#             Q(user__email__iregex=query) |  # <-- user__email
#             Q(realname__iregex=query) |
#             Q(bio__iregex=query)
#
#         ).distinct()
#
#     if request.headers.get('HX-Request'):
#         return render(request, 'users/_users_list.html', {
#             'profiles': profiles,
#             'query': query,
#             'total_count': profiles.count(),
#         })
#
#     return render(request, 'users/users_list.html', {
#         'profiles': profiles,
#         'query': query,
#         'total_count': profiles.count(),
#     })