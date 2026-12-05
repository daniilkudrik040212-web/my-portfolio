from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.http import HttpResponseForbidden
from .models import Article
from .forms import ArticleForm

def post_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'blog/post_list.html', {'articles': articles})

def post_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'blog/post_detail.html',{'article': article})

@login_required
def post_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('post_detail', pk=article.pk)
    else:
        form = ArticleForm()
    return render(request,'blog/post_form.html', {'form': form})

@login_required
def post_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if article.author != request.user:
        return HttpResponseForbidden("нет доступа")
    if request.method == 'POST':
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            return redirect('post_detail', pk=article.pk)
        else:
            form = ArticleForm(instance=article)
        return render(request, 'blog/post_form.html', {'form': form})

@login_required
def post_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if article.author != request.user:
        return HttpResponseForbidden("нет доступа")
    if request.method == 'POST':
        article.delete()
        return redirect('post_list')
    return render(request, 'blog/post_confirm_delete.html' , {'article': article})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('post_list')
    else:
        form = UserCreationForm()
    return render(request, 'blog/auth.html', {'form': form, 'title': 'регистрация'})
