import os
from decouple import config
from mongoengine import connect

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SECRET_KEY = config("DJANGO_SECRET_KEY")
DEBUG = config("DJANGO_DEBUG", default=False, cast=bool)
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.staticfiles',
    'graphene_django',
    'api',
]

GRAPHENE = {
    'SCHEMA': 'api.schema.schema'
}

MIDDLEWARE = [
    'django.middleware.common.CommonMiddleware',
]

ROOT_URLCONF = 'app.urls'

TEMPLATES = []
WSGI_APPLICATION = 'app.wsgi.application'

STATIC_URL = '/static/'

# MongoDB Connection
connect(
    db=config('MONGO_DB'),
    username=config('MONGO_USER'),
    password=config('MONGO_PASS'),
    host=f"mongodb://{config('MONGO_USER')}:{config('MONGO_PASS')}@{config('MONGO_HOST')}:{config('MONGO_PORT')}/{config('MONGO_DB')}?authSource=admin",
    alias='default'
)