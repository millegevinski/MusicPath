
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from .models import Song, Exercise, PracticeSession


def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()

    return render(request, "core/signup.html", {"form": form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("dashboard")
    else:
        form = AuthenticationForm()

    return render(request, "core/login.html", {"form": form})


@login_required
def user_logout(request):
    if request.method == "POST":
        logout(request)

    return redirect("login")


@login_required
def dashboard(request):
    today = timezone.localdate()
    week_start = today - timedelta(days=today.weekday())

    songs = Song.objects.filter(user=request.user)
    sessions = PracticeSession.objects.filter(user=request.user)

    total_practice_minutes = sum(
        session.duration_minutes for session in sessions
    )

    weekly_sessions = sessions.filter(
        date__gte=week_start,
        date__lte=today
    )

    weekly_practice_minutes = sum(
        session.duration_minutes for session in weekly_sessions
    )

    practice_dates = set(
        sessions.values_list("date", flat=True).distinct()
    )

    if today in practice_dates:
        streak_date = today
    elif today - timedelta(days=1) in practice_dates:
        streak_date = today - timedelta(days=1)
    else:
        streak_date = None

    practice_streak = 0

    while streak_date and streak_date in practice_dates:
        practice_streak += 1
        streak_date -= timedelta(days=1)

    context = {
        "total_songs": songs.count(),
        "learning_songs": songs.filter(status="learning").count(),
        "mastered_songs": songs.filter(status="mastered").count(),
        "recent_songs": songs.order_by("-created_at")[:5],
        "total_practice_minutes": total_practice_minutes,
        "total_practice_hours": total_practice_minutes // 60,
        "remaining_practice_minutes": total_practice_minutes % 60,
        "weekly_practice_minutes": weekly_practice_minutes,
        "weekly_practice_hours": weekly_practice_minutes // 60,
        "weekly_remaining_minutes": weekly_practice_minutes % 60,
        "practice_streak": practice_streak,
    }

    return render(request, "core/dashboard.html", context)


@login_required
def my_songs(request):
    songs = Song.objects.filter(user=request.user).order_by("title")

    return render(request, "core/my_songs.html", {"songs": songs})


@login_required
def add_song(request):
    if request.method == "POST":
        Song.objects.create(
            user=request.user,
            title=request.POST.get("title", "").strip(),
            artist=request.POST.get("artist", "").strip(),
            instrument=request.POST.get("instrument", "guitar"),
            key=request.POST.get("key", "").strip(),
            time_signature=request.POST.get("time_signature", "").strip(),
            bpm=request.POST.get("bpm", "").strip(),
            tuning=request.POST.get("tuning", "").strip(),
            difficulty=request.POST.get("difficulty", "intermediate"),
            status=request.POST.get("status", "to_learn"),
            notes=request.POST.get("notes", "").strip(),
        )

        return redirect("my_songs")

    return render(request, "core/add_song.html")


@login_required
def song_detail(request, song_id):
    song = get_object_or_404(
        Song,
        id=song_id,
        user=request.user
    )

    return render(request, "core/song_detail.html", {"song": song})


@login_required
def edit_song(request, song_id):
    song = get_object_or_404(
        Song,
        id=song_id,
        user=request.user
    )

    if request.method == "POST":
        song.title = request.POST.get("title", "").strip()
        song.artist = request.POST.get("artist", "").strip()
        song.instrument = request.POST.get("instrument", "guitar")
        song.key = request.POST.get("key", "").strip()
        song.time_signature = request.POST.get("time_signature", "").strip()
        song.bpm = request.POST.get("bpm", "").strip()
        song.tuning = request.POST.get("tuning", "").strip()
        song.difficulty = request.POST.get("difficulty", "intermediate")
        song.status = request.POST.get("status", "to_learn")
        song.notes = request.POST.get("notes", "").strip()

        song.save()

        return redirect("my_songs")

    return render(request, "core/edit_song.html", {"song": song})


@login_required
def delete_song(request, song_id):
    song = get_object_or_404(
        Song,
        id=song_id,
        user=request.user
    )

    if request.method == "POST":
        song.delete()
        return redirect("my_songs")

    return render(request, "core/delete_song.html", {"song": song})


@login_required
def exercises(request):
    exercise_list = Exercise.objects.filter(
        user=request.user
    ).order_by("title")

    return render(
        request,
        "core/exercises.html",
        {"exercises": exercise_list}
    )


@login_required
def add_exercise(request):
    if request.method == "POST":
        Exercise.objects.create(
            user=request.user,
            title=request.POST.get("title", "").strip(),
            instrument=request.POST.get("instrument", "guitar"),
            category=request.POST.get("category", "technique"),
            difficulty=request.POST.get("difficulty", "beginner"),
            description=request.POST.get("description", "").strip(),
            duration_minutes=request.POST.get("duration_minutes") or None,
        )

        return redirect("exercises")

    return render(request, "core/add_exercise.html")


@login_required
def exercise_detail(request, exercise_id):
    exercise = get_object_or_404(
        Exercise,
        id=exercise_id,
        user=request.user
    )

    return render(
        request,
        "core/exercise_detail.html",
        {"exercise": exercise}
    )


@login_required
def edit_exercise(request, exercise_id):
    exercise = get_object_or_404(
        Exercise,
        id=exercise_id,
        user=request.user
    )

    if request.method == "POST":
        exercise.title = request.POST.get("title", "").strip()
        exercise.instrument = request.POST.get("instrument", "guitar")
        exercise.category = request.POST.get("category", "technique")
        exercise.difficulty = request.POST.get("difficulty", "beginner")
        exercise.description = request.POST.get("description", "").strip()
        exercise.duration_minutes = (
            request.POST.get("duration_minutes") or None
        )

        exercise.save()

        return redirect(
            "exercise_detail",
            exercise_id=exercise.id
        )

    return render(
        request,
        "core/edit_exercise.html",
        {"exercise": exercise}
    )


@login_required
def practice_sessions(request):
    sessions = PracticeSession.objects.filter(
        user=request.user
    ).select_related("song", "exercise").order_by("-date", "-created_at")

    return render(
        request,
        "core/practice_sessions.html",
        {"sessions": sessions}
    )


@login_required
def add_practice_session(request):
    if request.method == "POST":
        song_id = request.POST.get("song") or None
        exercise_id = request.POST.get("exercise") or None

        song = None
        exercise = None

        if song_id:
            song = get_object_or_404(
                Song,
                id=song_id,
                user=request.user
            )

        if exercise_id:
            exercise = get_object_or_404(
                Exercise,
                id=exercise_id,
                user=request.user
            )

        PracticeSession.objects.create(
            user=request.user,
            instrument=request.POST.get("instrument", "guitar"),
            date=request.POST.get("date"),
            duration_minutes=request.POST.get("duration_minutes"),
            song=song,
            exercise=exercise,
            notes=request.POST.get("notes", "").strip(),
        )

        return redirect("practice_sessions")

    context = {
        "songs": Song.objects.filter(user=request.user).order_by("title"),
        "exercises": Exercise.objects.filter(user=request.user).order_by("title"),
        "today": timezone.localdate(),
    }

    return render(request, "core/add_practice_session.html", context)


@login_required
def practice_session_detail(request, session_id):
    session = get_object_or_404(
        PracticeSession.objects.select_related("song", "exercise"),
        id=session_id,
        user=request.user
    )

    return render(
        request,
        "core/practice_session_detail.html",
        {"session": session}
    )


@login_required
def edit_practice_session(request, session_id):
    session = get_object_or_404(
        PracticeSession,
        id=session_id,
        user=request.user
    )

    if request.method == "POST":
        song_id = request.POST.get("song") or None
        exercise_id = request.POST.get("exercise") or None

        song = None
        exercise = None

        if song_id:
            song = get_object_or_404(
                Song,
                id=song_id,
                user=request.user
            )

        if exercise_id:
            exercise = get_object_or_404(
                Exercise,
                id=exercise_id,
                user=request.user
            )

        session.instrument = request.POST.get("instrument", "guitar")
        session.date = request.POST.get("date")
        session.duration_minutes = request.POST.get("duration_minutes")
        session.song = song
        session.exercise = exercise
        session.notes = request.POST.get("notes", "").strip()

        session.save()

        return redirect(
            "practice_session_detail",
            session_id=session.id
        )

    context = {
        "session": session,
        "songs": Song.objects.filter(user=request.user).order_by("title"),
        "exercises": Exercise.objects.filter(user=request.user).order_by("title"),
    }

    return render(
        request,
        "core/edit_practice_session.html",
        context
    )


@login_required
def delete_practice_session(request, session_id):
    session = get_object_or_404(
        PracticeSession,
        id=session_id,
        user=request.user
    )

    if request.method == "POST":
        session.delete()
        return redirect("practice_sessions")

    return render(
        request,
        "core/delete_practice_session.html",
        {"session": session}
    )
