Django Job Board Project
This is a Django web application for managing job openings and user registrations with a custom user model. It utilizes Bootstrap for styling and includes features like user registration, job listing, detail views, and a resume upload system.

Features
Custom User Model: Handles user registration with custom fields like phone_number and joined_date.

Job Management: Users can view, search, and apply for job openings.

Admin Control: A company admin can create, update, and delete job postings through the Django admin interface.

Resume Upload: A dedicated model to handle job applications and resume file uploads.

Local Bootstrap: The project uses a locally hosted version of the Bootstrap framework.

Getting Started
These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

Prerequisites
Python 3.8 or higher

pip (Python package installer)

Git

1. Clone the repository
First, clone the project from the repository to your local machine using Git.

Bash

git clone <repository_url>
cd <project_directory>
2. Create a virtual environment
It is recommended to use a virtual environment to manage project dependencies.

Bash

python -m venv .venv
Activate the virtual environment:

On Windows:

Bash

.venv\Scripts\activate
On macOS and Linux:

Bash

source .venv/bin/activate
3. Install dependencies
Install all the required Python packages using the pip command.

Bash

pip install -r requirements.txt
Note: If the requirements.txt file is not present, you can create one by running pip freeze > requirements.txt after manually installing Django.

4. Project Setup
A. Download Bootstrap

Download Bootstrap from the official website and place the unzipped folder in a static directory at the root of your project. Your directory structure should look like this:

<project_directory>/
├── static/
│   └── bootstrap/
│       ├── css/
│       │   └── bootstrap.min.css
│       └── js/
│           └── bootstrap.bundle.min.js
└── manage.py
B. Apply Migrations

Apply the database migrations to create the necessary tables for your custom user model and job-related models.

Bash

python manage.py makemigrations accounts
python manage.py makemigrations jobs
python manage.py migrate
C. Create a Superuser

Create a superuser account to access the Django admin panel. This user will be an admin who can manage job postings.

Bash

python manage.py createsuperuser
Follow the prompts to set up your username, email, and password.

Running the Application
After completing the setup, you can run the development server.

Bash

python manage.py runserver
The application will be accessible at http://127.0.0.1:8000/.

URLs:

Job Listings: http://127.0.0.1:8000/

User Registration: http://127.0.0.1:8000/accounts/register/

User Login: http://127.0.0.1:8000/accounts/login/

Admin Panel: http://127.0.0.1:8000/admin/

From the admin panel, log in with the superuser account you created to add new job openings.
