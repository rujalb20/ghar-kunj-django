# Ghar Kunj – Real Estate Agency Website

Ghar Kunj is a responsive real estate agency website built with Django and Tailwind CSS. It helps users explore properties, filter listings, view property details, and submit requests for property visits.

## Features

- Responsive design for desktop, tablet, and mobile.
- Property listings with Buy and Rent options.
- Search and filters for locality, BHK, and maximum budget.
- Property detail pages with image galleries and amenities.
- Availability status for properties.
- Property visit request form.
- Contact form with database storage.
- Django Admin dashboard for managing properties and enquiries.
- Dynamic agency information through site settings.
- Cloudinary integration for media storage.

## Website Pages

1. **Home** – Hero section, property search, and featured properties.
2. **Properties** – Property listings with filtering and pagination.
3. **Property Details** – Property information, images, specifications, and visit requests.
4. **About** – Agency information, mission, and services.
5. **Contact** – Contact information and enquiry form.

## Technologies Used

- Python 3.12
- Django 5.2
- HTML5
- Tailwind CSS 4
- JavaScript
- SQLite (local development)
- Cloudinary (media storage)
- django-environ
- WhiteNoise
- Gunicorn

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rujalb20/ghar-kunj-django.git
cd ghar-kunj-django
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv venv
```

### 3. Install Python dependencies

On Windows:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure:
- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`

Use your own secret key and keep the `.env` file private.

### 5. Install frontend dependencies

```bash
npm install
```

### 6. Build the CSS

```powershell
npm.cmd exec -- tailwindcss -i ./theme.css -o ./static/css/output.css --minify
```

### 7. Apply database migrations

```powershell
.\venv\Scripts\python.exe manage.py migrate
```

### 8. Load demo content

```powershell
.\venv\Scripts\python.exe manage.py seed_demo
```

### 9. Start the development server

```powershell
.\venv\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Django Admin

The Django Admin dashboard allows administrators to manage property listings, property images, amenities, visit requests, contact messages, and agency settings.

Create an administrator account using:

```powershell
.\venv\Scripts\python.exe manage.py createsuperuser
```

Then visit `http://127.0.0.1:8000/admin/`.

## Rebranding Guide

The website can be rebranded through Django Admin and the theme configuration.

- Update the agency name, tagline, logo, and contact information through Site Settings.
- Manage property listings and images through Django Admin.
- Customize brand colors and typography in `theme.css`.

## Image Credits

Demo property images are sourced from free stock photography platforms such as Unsplash and Pexels.

Add the original image source links and photographer credits here before final submission.

## Project Repository

[GitHub – Ghar Kunj](https://github.com/rujalb20/ghar-kunj-django)

---

**Ghar Kunj** – Make it about finding your dream property.
