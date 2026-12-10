
# MusicPath

## Distinctiveness and Complexity

MusicPath is a web application designed to help musicians organize their music studies and track their practice progress.

The idea behind the project is to provide a personal space where users can manage songs they want to learn, organize musical exercises, and keep a record of their practice sessions.

Unlike a social network or a simple to-do list, MusicPath focuses on the organization of individual music learning. Users can track different instruments, song difficulty levels, musical details, exercise categories, and practice duration.

The application also includes a personal dashboard with practice statistics and a Practice Streak feature. The streak tracks consecutive days of practice, encouraging users to maintain consistency, build a regular practice habit, and stay motivated throughout their musical learning journey.

The application was built using Django and SQLite, with HTML, CSS, and JavaScript on the frontend.

Its complexity comes from the interaction between multiple related data models, user-specific data management, authentication, and CRUD functionality. Each user manages their own songs, exercises, and practice sessions. Practice sessions can also be associated with a song or an exercise, allowing users to connect their practice history to their learning activities.

## Features

- User registration, login, and logout.
- Personal dashboard with music practice statistics.
- Practice Streak to encourage consistency and motivate users to practice regularly.
- Song management: add, view, edit, and delete songs.
- Instrument, difficulty, status, key, time signature, BPM, and tuning information.
- Exercise management: add, view, and edit exercises.
- Exercise categories, instruments, difficulty levels, and estimated duration.
- Practice session management: create, view, edit, and delete sessions.
- Practice sessions can be associated with songs and exercises.
- User-specific data access.
- Responsive interface for desktop and mobile devices.

## Project Structure

- `manage.py`: Django command-line utility.
- `config/`: Main Django project configuration and URL routing.
- `core/`: Main application containing models, views, URLs, tests, templates, and static files.
- `core/models.py`: Database models for songs, exercises, and practice sessions.
- `core/views.py`: Application logic and request handling.
- `core/templates/core/`: HTML templates.
- `core/static/core/`: CSS and JavaScript files.
- `db.sqlite3`: SQLite database used during development.

## Technologies

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript

## How to Run the Application

1. Clone or download the project.
2. Open a terminal in the project directory.
3. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

7. Open the application in your browser at:

   `http://127.0.0.1:8000/`

To create an administrator account, run:

```bash
python manage.py createsuperuser
```
