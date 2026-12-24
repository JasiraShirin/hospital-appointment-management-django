# Mediplus - Hospital Appointment Management

A Django website for a hospital, with a public site where patients can find doctors and book appointments online, and an admin area where staff manage doctors, appointments and enquiries.

> **Demo project.** The hospital name, phone number, address, fees, statistics and health articles are sample content. Photos are stock images.

## Screenshots

### Public website

| Home | Doctors |
|------|---------|
| ![Home page](docs/screenshots/home.png) | ![Doctors page](docs/screenshots/doctors.png) |

| Book an appointment | Health blog |
|---------------------|-------------|
| ![Appointment page](docs/screenshots/appointment.png) | ![Blog article](docs/screenshots/blog.png) |

### Admin area

| Login | Dashboard |
|-------|-----------|
| ![Admin login](docs/screenshots/admin-login.png) | ![Admin dashboard](docs/screenshots/admin-dashboard.png) |

![Manage doctors](docs/screenshots/admin-doctors.png)

## Features

**Public website**
- Home page with hospital information, services, consultation fees and latest health articles
- Doctors directory with photos and specialities
- Online appointment booking (choose a doctor and a preferred date)
- Services page, contact form and health blog
- Sample content set in an Indian context (Kochi, Kerala; IST timings; fees in rupees)

**Admin area**
- Register and login for staff
- Dashboard with live counts of doctors, appointments and enquiries
- Add, edit and delete doctors (with photo upload)
- View all appointments booked from the website
- View enquiries sent through the contact form

## Tech stack

- Python 3 and Django 5.2
- SQLite database
- HTML, CSS and JavaScript (jQuery) with a custom blue and navy theme
- Bootstrap (admin area)

## Run locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/hh for the website, or http://127.0.0.1:8000/ to register an admin account for the admin area.

The database starts empty. Register an admin, log in, and add a doctor from the dashboard so the doctors page and the appointment form have someone to show.

## Run the tests

```bash
python manage.py test
```

## Project structure

```
backend/     Admin area: models, views, templates and admin theme
frontend/    Public website: pages, appointment and contact forms, static files
project/     Django settings and URL configuration
docs/        Screenshots used in this README
```

Hospital details shown across the site (name, phone, email, address) are set in `frontend/context.py`.
Health articles are in `frontend/articles.py`.

## Notes

- `DEBUG` is on and the secret key is the default one. This is fine for a local demo, but both must be changed before hosting the project anywhere real.
- Admin passwords are hashed with Django's PBKDF2 hasher, never stored in plain text.
- The admin area uses a simple session-based login written for this demo, rather than Django's built-in user system.

## Credits

The visual design of the public website is based on the free **Mediplus** HTML template by WPThemesGrid (the original credit is kept in the header of `frontend/static/js/main.js`). The Django backend, database models, appointment booking, admin area and its theme, tests, and all page content were written for this project.
