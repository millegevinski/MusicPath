
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Song(models.Model):

    INSTRUMENT_CHOICES = [
        ("guitar", "Guitar"),
        ("bass", "Bass"),
        ("drums", "Drums"),
        ("piano", "Piano / Keyboard"),
        ("vocals", "Vocals"),
        ("other", "Other"),
    ]

    DIFFICULTY_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    STATUS_CHOICES = [
        ("to_learn", "To Learn"),
        ("learning", "Learning"),
        ("mastered", "Mastered"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="songs"
    )

    title = models.CharField(max_length=150)
    artist = models.CharField(max_length=150)

    instrument = models.CharField(
        max_length=20,
        choices=INSTRUMENT_CHOICES,
        default="guitar"
    )

    key = models.CharField(max_length=20, blank=True)

    time_signature = models.CharField(
        max_length=10,
        blank=True
    )

    bpm = models.CharField(
        max_length=30,
        blank=True
    )

    tuning = models.CharField(
        max_length=50,
        blank=True
    )

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default="intermediate"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="to_learn"
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.artist}"


class Exercise(models.Model):

    INSTRUMENT_CHOICES = [
        ("guitar", "Guitar"),
        ("bass", "Bass"),
        ("drums", "Drums"),
        ("piano", "Piano / Keyboard"),
        ("vocals", "Vocals"),
        ("other", "Other"),
    ]

    CATEGORY_CHOICES = [
        ("technique", "Technique"),
        ("scales", "Scales"),
        ("rhythm", "Rhythm"),
        ("theory", "Music Theory"),
        ("ear_training", "Ear Training"),
        ("improvisation", "Improvisation"),
        ("other", "Other"),
    ]

    DIFFICULTY_CHOICES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="exercises"
    )

    title = models.CharField(max_length=150)

    instrument = models.CharField(
        max_length=20,
        choices=INSTRUMENT_CHOICES,
        default="guitar"
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
        default="technique"
    )

    difficulty = models.CharField(
        max_length=20,
        choices=DIFFICULTY_CHOICES,
        default="beginner"
    )

    description = models.TextField()

    duration_minutes = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class PracticeSession(models.Model):

    INSTRUMENT_CHOICES = [
        ("guitar", "Guitar"),
        ("bass", "Bass"),
        ("drums", "Drums"),
        ("piano", "Piano / Keyboard"),
        ("vocals", "Vocals"),
        ("other", "Other"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="practice_sessions"
    )

    instrument = models.CharField(
        max_length=20,
        choices=INSTRUMENT_CHOICES,
        default="guitar"
    )

    date = models.DateField(default=timezone.localdate)

    duration_minutes = models.PositiveIntegerField()

    song = models.ForeignKey(
        Song,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="practice_sessions"
    )

    exercise = models.ForeignKey(
        Exercise,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="practice_sessions"
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_instrument_display()} - {self.date}"
