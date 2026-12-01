"""
Configurações do projeto 'sistema'.

Versão sem banco de dados: apenas serve páginas web (templates + arquivos
estáticos). Por isso admin, auth, sessions e messages não estão instalados.
"""
from pathlib import Path

# Caminho onde está o projeto no sistema operacional
BASE_DIR = Path(__file__).resolve().parent.parent

# Chave de criptografia (trocar em produção)
SECRET_KEY = "django-insecure-troque-esta-chave-em-producao"

# Mostra erros em desenvolvimento. Em produção, mude para False.
DEBUG = True

# Domínios permitidos para a aplicação
ALLOWED_HOSTS = []

# Aplicações instaladas
INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "cadastro",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Arquivo de URLs principal do projeto
ROOT_URLCONF = "sistema.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,  # procura em cadastro/templates/
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
            ],
        },
    },
]

WSGI_APPLICATION = "sistema.wsgi.application"

# Sem banco de dados
DATABASES = {}

# Internacionalização
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

# Arquivos estáticos (CSS, imagens) -> cadastro/static/
STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
