from django.urls import path
from . import views

urlpatterns = [
    path("", views.meme_feed, name="meme_feed"),
    path("<int:pk>/edit/", views.edit_meme, name="edit_meme"),
    path("<int:pk>/like/", views.like_meme, name="like_meme"),
    path("<int:pk>/delete/", views.delete_meme, name="delete_meme"),
]