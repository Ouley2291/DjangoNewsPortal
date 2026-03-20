from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Article, Category, Comment

from .forms import CommentForm, NewArticleForm, SearchForm


def article_page(request, id):
    article = get_object_or_404(Article, pk=id)
    all_articles = Article.objects.order_by("-created_at")
    top_articles = all_articles.exclude(pk=article.pk)[0:4]

    comments = article.comments.all()

    form = CommentForm()

    return render(request, "articles/article_page.html", {
        "article": article,
        "top_articles": top_articles,
        "comments": comments,
        "form": form
    })


@login_required
def comment_view(request, id):
    article = get_object_or_404(Article, pk=id)

    if request.method == "POST":
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)

            comment.author = request.user
            comment.article = article
            comment.save()

    return redirect("articles:article_page", id=id)


@login_required
def add_article(request):
    if request.method == "POST":
        form = NewArticleForm(request.POST, request.FILES)

        if form.is_valid():
            article = form.save(commit=False)
            article.creator = request.user
            article.save()
            return redirect("articles:article_page", id=article.pk)

    else:
        form = NewArticleForm()  

    return render(request, "articles/add_article.html", {
        "form": form,
    })


def browse(request,category=None):
    articles = Article.objects.all().order_by("-created_at")
    categories = Category.objects.all().order_by("name")

    form = SearchForm(request.GET)
    query = request.GET.get("query")

    if query == "":
        return redirect('articles:browse')

    if form.is_valid():
        query = form.cleaned_data['input']
        if query:
            articles = articles.filter(title__icontains=query)

    return render(request, "articles/browse.html", {
        "articles": articles,
        "categories": categories,
        "form": form,
        "query": query
    })


def category_articles(request, category_id):
    articles = Article.objects.filter(category_id=category_id).order_by("-created_at")
    categories = Category.objects.all().order_by("name")

    form = SearchForm(request.GET)
    query = request.GET.get("query")

    if query == "":
        return redirect('articles:browse')

    if form.is_valid():
        query = form.cleaned_data['input']
        if query:
            articles = articles.filter(title__icontains=query)

    return render(request, "articles/browse.html", {
        "articles": articles,
        "categories": categories,
        "form": form,
        "query": query
    })