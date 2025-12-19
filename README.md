# Device Monitoring API

This project is a Django-based REST API designed to monitor devices and their power
readings. Each device can have multiple readings, and the system provides endpoints
to fetch device information along with summarized power data.

The application is built to handle time-series data reliably and supports safe
data ingestion without duplication.



# Tech Stack

- Python 3.x
- Django
- Django REST Framework
- SQLite (default Django database)



# Setup Instructions
1.Navigate to the Project directory
inside project folder containing `manage.py`
2.Create and activate a virtual environment
3.Install Dependencies
4.Apply database migrations
5.Run the development server
6.API endpoints

# Serializers & ViewSets

- Django REST Framework serializers are used to convert Django model instances
  into JSON responses and to validate incoming request data.
- `DeviceSerializer` handles device-related data, while `ReadingSerializer`
  handles reading-specific data.
- ViewSets are used to organize API logic and reduce boilerplate code.
- Custom actions in ViewSets are used for endpoints such as device summaries.

```bash
python -m venv venv
source venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
http://127.0.0.1:8000/
GET /api/devices/







