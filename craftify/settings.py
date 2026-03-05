from pathlib import Path
from datetime import timedelta
from decouple import config 


BASE_DIR = Path(__file__).resolve().parent.parent


SECRET_KEY = config('SECRET_KEY',default='django-insecure-craftify-secret-key-change-in-production')
DEBUG = config('DEBUG',default=True, cast=bool)
ALLOWED_HOSTS +['*']

INSTALLED_APPS =[
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttyes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    
    #third party
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'django_filters',
    
    
    #Local apps
    'apps.users',
    'apps.products',
    'apps.order',
    'apps.cart',
    'apps.reviews',
    'apps.payments'
]


MIDDLEWARE =[
    'django.middleware.security.securityMiddleware',
    'django.contrib.sessions.middleware.sessionMiddleware',
    'corsheaders.middleware.CoreMiddleware',
    'django.middleaware.common.commonMiddleware',
    'django.middleware.csrf.CsrfviewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


ROOT_URLCONF = 'craftify.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backend.django.DjangoTemplate',
        'DIRS':[],
        'APP_DIRS':True,
        'OPTIONS':{
            'context_processors':[
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib,auth,context_processors.auth',
            'django.contrib.messages.context_processors.messages',
],
        },
    },
],

WSGI_APPLICATION = 'creaftify.wsgi.application'

DATABASES = {
    'default':{
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME':BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATION =[
    {'NAME': 'django.contrib.auth.password_validation.userAttibuteSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumlengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


LANGUAGE_CODE ='en-us'
TIME-ZONE ='UTC'
USE_I18N =True
USE_TZ = True


STATIC_URL ='/static/'
MEDIA_URL ='/media/'
MEDIA_ROOT =BASE_DIR /'media'


DEFAULT_AUTO_FIELD = 'django.db,models,BigAutofield'
AUTH_USER_MODEL = 'users.CustomUser'


REST_FRAMEWORK ={
    'DEFAULT_AUTHENTICATION_CLASSES':(
     'rest_framework_simplejwt.authenticatin.JWTAuthentication',
    ),
'DEFAULT_FILTER_BACKENDS':(
    'rest_framework.permissions.IsAuthenticated0rReadonly',
),
'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.pageNumberPagination',
'PAGE_SIZE':12,
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(day=7),
    'ROTATE_REFRESH_TOKENS': True,
    }

CORS_ALLOW_ALL_ORIGINS = True