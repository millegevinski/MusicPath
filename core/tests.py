
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Song, Exercise, PracticeSession


class MusicPathModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword123"
        )

    def test_song_creation(self):
        song = Song.objects.create(
            user=self.user,
            title="Toxicity",
            artist="System of a Down"
        )

        self.assertEqual(song.title, "Toxicity")
        self.assertEqual(song.artist, "System of a Down")
        self.assertEqual(song.user, self.user)

    def test_exercise_creation(self):
        exercise = Exercise.objects.create(
            user=self.user,
            title="Drum Coordination",
            description="Practice kick and snare coordination."
        )

        self.assertEqual(exercise.title, "Drum Coordination")
        self.assertEqual(exercise.user, self.user)

    def test_practice_session_creation(self):
        session = PracticeSession.objects.create(
            user=self.user,
            instrument="guitar",
            duration_minutes=30
        )

        self.assertEqual(session.duration_minutes, 30)
        self.assertEqual(session.user, self.user)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 302)

    def test_dashboard_loads_for_authenticated_user(self):
        self.client.login(
            username="testuser",
            password="testpassword123"
        )

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
