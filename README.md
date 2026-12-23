# Mediplus - Hospital Appointment Management (demo project)

A Django demo website for a hospital, with a public site and an admin area.

**Public site:** home, doctors, services, health blog, contact, and online appointment booking.
**Admin area:** login, dashboard, add/edit/delete doctors, view appointments and contact enquiries.

> This is a demo project with sample content (hospital name, phone number, address, fees and articles are placeholders).

## Run locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open:

| Page | URL |
|------|-----|
| Public home | http://127.0.0.1:8000/hh |
| Admin register (create your admin account first) | http://127.0.0.1:8000/ |
| Admin login | http://127.0.0.1:8000/ll |
| Admin dashboard | http://127.0.0.1:8000/oo |

Add a doctor from the admin dashboard so the doctors page and the appointment form have someone to show.

## Run the tests

```bash
python manage.py test
```

## Editing hospital details

Name, phone, email and address shown across the site are set in `frontend/context.py`.
Health articles are in `frontend/articles.py`.

## Note

`DEBUG` is on and the secret key is the default one, which is fine for a local demo but must be changed before hosting this anywhere real.
