Django Database to Excel Converter

A Django-based web application that converts SQL database data into Excel files using database connection URLs.

Features:-

->Accepts database connection URLs

->Supports SQLite, PostgreSQL, and MySQL

->Automatically detects database tables

->Exports data into Excel (.xlsx) format

->Each table is saved as a separate Excel sheet

->Includes input validation and error handling

->Simple and clean UI using Bootstrap

Tech Stack:-

->Django

->SQLAlchemy

->Pandas

->OpenPyXL

Working:-

->User enters a valid SQL database connection URL

->Django connects to the database using SQLAlchemy

->Available tables are detected dynamically

->Data is extracted using Pandas

->An Excel file is generated in memory

->The Excel file is downloaded through the browser

Setup & Run:-

git clone https://github.com/YOUR_USERNAME/django-database-to-excel.git

cd django-database-to-excel

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver



Open in browser:

http://127.0.0.1:8000/

Sample Test Connection
sqlite:///db.sqlite3

Notes:-

1.Supports relational (SQL) databases only

2.NoSQL databases like MongoDB are not supported

3.Useful for data export, reporting, and analysis