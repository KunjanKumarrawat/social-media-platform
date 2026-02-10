from django.urls import path

from . import views


app_name = "social"

urlpatterns = [
    path("", views.feed_view, name="feed"),
    path("u/<str:username>/", views.profile_view, name="profile"),
    path("u/<str:username>/follow-toggle/", views.follow_toggle_view, name="follow_toggle"),
    path("post/<int:post_id>/like-toggle/", views.like_toggle_view, name="like_toggle"),
    path("post/<int:post_id>/comment/", views.add_comment_view, name="add_comment"),
]

