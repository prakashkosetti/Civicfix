# CivicFix

A Django web app where residents report civic problems such as potholes, garbage and broken streetlights, and staff track them until they are resolved.

## Features

**For residents**
- Create an account and log in
- Report a problem with a category, priority, location, optional photo and a pin on a map
- Browse all complaints, search by title or location, and filter by status or category
- Support (upvote) complaints
- Edit or delete your own complaints while they are still pending

**For staff**
- Update a complaint’s status (Pending, In progress, Resolved) and add a remark
- Dashboard with status counts, a category breakdown and a map of reported spots
- Export complaints to CSV

## Built with

Python, Django, SQLite, Bootstrap 5, Leaflet and OpenStreetMap

## Run locally (Windows)

```bash
git clone https://github.com/prakashkosetti/Civicfix.git
cd Civicfix
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations complaints
python manage.py migrate
python manage.py seed
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000

On macOS or Linux, activate the environment with `source venv/bin/activate`.

The superuser account you create has staff access, including the dashboard.

## Note

The included settings are for local development only. Before deploying, set a private `SECRET_KEY`, turn off `DEBUG` and update `ALLOWED_HOSTS`.
