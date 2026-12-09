
from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("", views.dashboard, name="dashboard"),

    path("songs/", views.my_songs, name="my_songs"),
    path("songs/add/", views.add_song, name="add_song"),
    path("songs/<int:song_id>/", views.song_detail, name="song_detail"),
    path("songs/<int:song_id>/edit/", views.edit_song, name="edit_song"),
    path("songs/<int:song_id>/delete/", views.delete_song, name="delete_song"),

    path("exercises/", views.exercises, name="exercises"),
    path("exercises/add/", views.add_exercise, name="add_exercise"),
    path("exercises/<int:exercise_id>/", views.exercise_detail, name="exercise_detail"),
    path("exercises/<int:exercise_id>/edit/", views.edit_exercise, name="edit_exercise"),

    path("practice/", views.practice_sessions, name="practice_sessions"),
    path("practice/add/", views.add_practice_session, name="add_practice_session"),
    path("practice/<int:session_id>/", views.practice_session_detail, name="practice_session_detail"),
    path("practice/<int:session_id>/edit/", views.edit_practice_session, name="edit_practice_session"),
    path("practice/<int:session_id>/delete/", views.delete_practice_session, name="delete_practice_session"),
]
