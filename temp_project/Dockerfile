FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /code
#COPY OUR LIBRARIES REQUIREMENTS
COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

#copy application code into /code
COPY . .

# RUN COLLECT STATIC
#comment out.
RUN python manage.py collectstatic --noinput

#FOR TESTING
EXPOSE 8000

# RUN GUNICORN, AND BIND BY PORT 8000
CMD ["gunicorn", "temp_project.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]