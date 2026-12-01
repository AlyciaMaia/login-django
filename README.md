# django1 — página web em Django (sem banco de dados)

Projeto `sistema` + app `cadastro`, conforme o passo a passo do PDF.

## Estrutura

```
django1/
├── manage.py
├── requirements.txt
├── sistema/                  # configurações do projeto
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py               # include('cadastro.urls')
│   ├── wsgi.py
│   └── asgi.py
└── cadastro/                 # aplicação
    ├── urls.py               # path('', views.paginaExterna, name='externa')
    ├── views.py              # paginaExterna -> cadastro/pagina.html
    ├── templates/cadastro/pagina.html
    └── static/
        ├── css/estilo.css
        └── img/logo1.png
```

## Como executar (Windows / PowerShell)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

Abra http://127.0.0.1:8000/ no navegador. Para sair: CTRL + C.

No Linux/macOS, ative a venv com `source venv/bin/activate`.
