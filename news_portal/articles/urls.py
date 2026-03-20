from django.urls import path

from . import views

app_name = "articles"

urlpatterns = [
    path("add_article", views.add_article, name="add_article"),
    path("article_page/<int:id>", views.article_page, name="article_page"),
    path("comment_view/<int:id>", views.comment_view, name="comment_view"),
    path("browse/", views.browse, name="browse"),
    path("browse/<str:category>/", views.browse, name="browse"),
    path("category/<int:category_id>/", views.category_articles, name="category_articles"),
]