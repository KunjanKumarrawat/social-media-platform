from __future__ import annotations

from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import HttpRequest, HttpResponse, JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Comment, Follow, Like, Post, Profile


User = get_user_model()


def signup_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        password2 = request.POST.get("password2", "")

        if not username or not password:
            messages.error(request, "Username and password are required.")
        elif password != password2:
            messages.error(request, "Passwords do not match.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username is already taken.")
        else:
            user = User.objects.create_user(username=username, password=password)
            Profile.objects.create(user=user)
            login(request, user)
            return redirect("social:feed")

    return render(request, "social/signup.html")


@login_required
def feed_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        content = request.POST.get("content", "").strip()
        if content:
            Post.objects.create(author=request.user, content=content)
            messages.success(request, "Post created.")
            return redirect("social:feed")
        else:
            messages.error(request, "Post content cannot be empty.")

    posts = Post.objects.select_related("author").prefetch_related("likes", "comments__author")
    liked_post_ids = set(
        Like.objects.filter(user=request.user, post__in=posts).values_list("post_id", flat=True)
    )

    context = {
        "posts": posts,
        "liked_post_ids": liked_post_ids,
    }
    return render(request, "social/feed.html", context)


@login_required
def profile_view(request: HttpRequest, username: str) -> HttpResponse:
    profile_user = get_object_or_404(User, username=username)
    Profile.objects.get_or_create(user=profile_user)

    posts = (
        Post.objects.filter(author=profile_user)
        .select_related("author")
        .prefetch_related("likes", "comments__author")
    )
    liked_post_ids = set(
        Like.objects.filter(user=request.user, post__in=posts).values_list("post_id", flat=True)
    )

    is_own_profile = profile_user == request.user
    is_following = False
    if not is_own_profile:
        is_following = Follow.objects.filter(
            follower=request.user, following=profile_user
        ).exists()

    context = {
        "profile_user": profile_user,
        "is_own_profile": is_own_profile,
        "is_following": is_following,
        "posts": posts,
        "liked_post_ids": liked_post_ids,
    }
    return render(request, "social/profile.html", context)


@login_required
@require_POST
def follow_toggle_view(request: HttpRequest, username: str):
    if request.user.username == username:
        return HttpResponseBadRequest("Cannot follow yourself.")

    target_user = get_object_or_404(User, username=username)
    try:
        follow, created = Follow.objects.get_or_create(
            follower=request.user, following=target_user
        )
        if not created:
            follow.delete()
            messages.info(request, f"You unfollowed {target_user.username}.")
        else:
            messages.success(request, f"You are now following {target_user.username}.")
    except IntegrityError:
        messages.error(request, "Error updating follow status.")

    return redirect("social:profile", username=username)


def _is_ajax(request: HttpRequest) -> bool:
    return request.headers.get("x-requested-with") == "XMLHttpRequest"


@login_required
@require_POST
def like_toggle_view(request: HttpRequest, post_id: int):
    post = get_object_or_404(Post, id=post_id)
    liked = False
    try:
        like, created = Like.objects.get_or_create(post=post, user=request.user)
        if not created:
            like.delete()
            liked = False
        else:
            liked = True
    except IntegrityError:
        return HttpResponseBadRequest("Error toggling like.")

    if _is_ajax(request):
        return JsonResponse({"liked": liked, "likes_count": post.likes_count})

    return redirect(request.META.get("HTTP_REFERER", "social:feed"))


@login_required
@require_POST
def add_comment_view(request: HttpRequest, post_id: int):
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get("content", "").strip()
    if content:
        Comment.objects.create(post=post, author=request.user, content=content)
        messages.success(request, "Comment added.")
    else:
        messages.error(request, "Comment cannot be empty.")

    if _is_ajax(request):
        # For simplicity just return success; UI will refresh on client if desired.
        return JsonResponse({"ok": True})

    return redirect(request.META.get("HTTP_REFERER", "social:feed"))

