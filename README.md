🚀 Django Database to Excel Converter

A Django-based web application that enables users to export SQL database data into Excel files using database connection URLs. The application dynamically detects database tables and converts them into well-structured Excel worksheets, making it ideal for reporting, data analysis, and backups.

✨ Features

Accepts SQL database connection URLs

Supports SQLite, PostgreSQL, and MySQL

Automatically detects available database tables

Exports data to Excel (.xlsx) format

Saves each database table as a separate Excel sheet

Includes input validation and error handling

Simple and responsive Bootstrap-based UI

🛠️ Tech Stack

Django – Backend framework

SQLAlchemy – Database connectivity

Pandas – Data extraction and manipulation

OpenPyXL – Excel file generation

Bootstrap – UI styling

⚙️ How It Works

User enters a valid SQL database connection URL

Django connects to the database using SQLAlchemy

Available tables are detected dynamically

Data is extracted using Pandas

An Excel file is generated in memory

The file is downloaded through the browser

📦 Installation & Setup

1️⃣ Clone the Repository
'''bash
git clone https://github.com/YOUR_USERNAME/django-database-to-excel.git
cd django-database-to-excel
'''

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Apply Migrations
python manage.py migrate

4️⃣ Run the Server
python manage.py runserver

🌐 Access the Application

Open your browser and navigate to:

http://127.0.0.1:8000/

🧪 Sample Test Connection
sqlite:///db.sqlite3

⚠️ Notes

Supports relational (SQL) databases only

NoSQL databases like MongoDB are not supported

Best suited for data export, reporting, and analysisorting, and analysis
