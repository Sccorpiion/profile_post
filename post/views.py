from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.template.loader import render_to_string

from post.forms import PostEditForm, PostCreateForm
from post.models import Post, Category


# Create your views here.

def index(request):
    return render(request, 'posts/index.html')


def post_view(request, category_slug=None):
    posts = Post.objects.all()
    category_obj = None  # Отдельная переменная!

    if category_slug:
        category_obj = get_object_or_404(Category, slug=category_slug)
        posts = posts.filter(category=category_obj)

    sort_param = request.GET.get('sort', 'newest')

    # Словарь с вариантами сортировки
    sort_options = {
        'newest': '-created',
        'oldest': 'created',
        'title': 'title',
        'title_desc': '-title',
        'author': 'author__username',
    }

    # Применяем сортировку
    order_by = sort_options.get(sort_param, '-created')
    posts = posts.order_by(order_by)


        # Добавьте эту строку:
    # all_categories = Category.objects.all()

    # КЛЮЧЕВОЙ МОМЕНТ: аннотируем категории количеством постов
    categories = Category.objects.annotate(
        post_count=Count('post')
    ).order_by('-post_count')


    context = {
        'posts': posts,
        'category': category_obj,  # Теперь не будет конфликта имен
        'categories': categories,
        'current_sort': sort_param,
        'sort_options': sort_options,
    }


    return render(request, 'posts/home.html', context)

def post_page_view(request, pk):
    post = get_object_or_404(
        Post.objects.select_related('author').prefetch_related('category'),
        id=pk
    )

    context = {'post': post}

    return render(request, 'posts/post_page.html', context)


@login_required
def post_edit_view(request, pk):
    post = get_object_or_404(Post, id=pk, author=request.user)

    if request.method == 'POST':
        form = PostEditForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Пост обновлен')
            return redirect('post_page', pk=post.id)
    else:
        form = PostEditForm(instance=post)

    context = {'form': form,
               'post': post}
    return render(request, 'posts/post_edit.html', context)



@login_required
def post_create_view(request):
    if request.method == 'POST':
        form = PostCreateForm(request.POST)
        if form.is_valid():
            # Сохраняем пост с указанием автора
            post = form.save(commit=False)
            post.author = request.user  # Устанавливаем текущего пользователя как автора
            post.save()
            form.save_m2m()  # Сохраняем ManyToMany поля (категории)

            messages.success(request, '✅ Пост успешно создан!')
            return redirect('post_page', pk=post.id)
    else:
        form = PostCreateForm()

    context = {
        'form': form,
        'title': 'Создание нового поста'
    }

    return render(request, 'posts/post_create.html', context)