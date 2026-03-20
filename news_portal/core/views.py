from django.shortcuts import render

from articles.models import Article, Category

def index(request):
    all_articles = Article.objects.order_by("-created_at")
    main_article = all_articles[0]
    top_articles = all_articles[1:5]
    bottom_articles = all_articles[5:11]

    return render(request, "core/index.html", {
        "main_article": main_article,
        "top_articles": top_articles,
        "bottom_articles": bottom_articles
    })


