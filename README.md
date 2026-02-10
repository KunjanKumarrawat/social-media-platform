# Mini Social Media App

A minimal social media-style web app built with **Django**, **HTML**, **CSS**, and **JavaScript**.

Features:

- **User accounts**: sign up, log in, log out
- **User profiles**: profile page with username and bio
- **Posts & comments**: create posts, comment on posts
- **Like system**: like/unlike posts with live counter updates (AJAX)
- **Follow system**: follow/unfollow other users

## Tech stack

- **Backend**: Django (Python)
- **Frontend**: HTML templates, CSS for styling, vanilla JavaScript for interactions
- **Database**: SQLite (default Django DB, file-based)

## Project structure (key files)

- `manage.py` – Django management entry point
- `config/` – Django project settings and URL configuration
- `social/` – app with models, views, URLs, and admin registration
- `templates/` – HTML templates (`base.html`, feed, profile, auth)
- `static/` – CSS and JS assets

## Setup instructions (Windows / general)

1. **Create & activate a virtual environment (recommended)**

   ```bash
   cd "c:\Users\Admin\Desktop\Social Media Platform"
   python -m venv venv
   venv\Scripts\activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Apply database migrations**

   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin panel)**

   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**

   ```bash
   python manage.py runserver
   ```

6. **Use the app**

   - Visit `http://127.0.0.1:8000/` for the main feed (you will be redirected to log in / sign up).
   - Visit `http://127.0.0.1:8000/admin/` for the Django admin (if you created a superuser).

## How it works

- **Authentication**
  - Uses Django's built-in user model and auth views for login/logout.
  - Custom `signup` view for simple registration.

- **Models (in `social/models.py`)**
  - `Profile`: One-to-one with `User`, stores `bio` and optional `avatar_url`.
  - `Post`: Text posts authored by users, ordered by newest first.
  - `Comment`: Comments linked to posts and authors.
  - `Like`: User likes on posts (unique per user/post).
  - `Follow`: Follower/following relationships between users (unique per pair).

- **Key views**
  - `feed_view`: main timeline, shows all posts and lets you create a new post.
  - `profile_view`: user profile page with that user's posts and follow/unfollow.
  - `like_toggle_view`: toggles the like status for a post; returns JSON for AJAX.
  - `add_comment_view`: adds a comment to a post.
  - `signup_view`: registers a new user and logs them in.

- **Frontend**
  - `templates/base.html`: shared layout, nav bar, and message display.
  - `templates/social/feed.html`: main feed UI with posts, likes, and comments.
  - `templates/social/profile.html`: profile page and follow button.
  - `templates/registration/login.html` and `templates/social/signup.html`: auth pages.
  - `static/css/styles.css`: modern, card-based layout and styling.
  - `static/js/main.js`: handles like button toggling via AJAX and auto-growing textareas.

## Next steps / ideas

- Add profile editing (update bio, avatar).
- Add pagination or infinite scroll to the feed.
- Add image uploads for posts using Django's media support.
- Improve validation and error handling for all forms.

