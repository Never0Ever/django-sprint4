from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


def get_published_posts():
    """Базовый queryset: опубликованные посты с опубликованной категорией."""
    return Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    ).select_related('author', 'category', 'location')


def index(request):
    posts = get_published_posts().order_by('-pub_date')[:5]
    return render(request, 'blog/index.html', {'post_list': posts})


def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug, is_published=True)
    posts = (
        Post.objects.filter(
            category=category,
            is_published=True,
            pub_date__lte=timezone.now(),
        )
        .select_related('author', 'category', 'location')
        .order_by('-pub_date')
    )
    return render(
        request,
        'blog/category.html',
        {'category': category, 'post_list': posts},
    )


def post_detail(request, pk):
    post = get_object_or_404(
        Post,
        pk=pk,
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )
    return render(request, 'blog/post_detail.html', {'post': post})
