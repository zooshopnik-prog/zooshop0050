# Deploy to PythonAnywhere

Demo domain:

```text
https://yurii0050.pythonanywhere.com
```

GitHub repository:

```text
https://github.com/Yurii-Taran50/zooshop.git
```

## 1. Clone the project

Open a Bash console on PythonAnywhere:

```bash
cd ~
git clone https://github.com/Yurii-Taran50/zooshop.git
cd zooshop
```

## 2. Create a virtualenv

Use Python 3.12 or newer:

```bash
mkvirtualenv --python=python3.12 zooshop-venv
pip install -r requirements.txt
```

If `python3.12` is unavailable, choose the newest Python version available in PythonAnywhere that supports Django 6.

## 3. Set environment variables

In the PythonAnywhere Web tab, add environment variables or export them in the virtualenv activation script:

```bash
export DJANGO_DEBUG=False
export DJANGO_ALLOWED_HOSTS=yurii0050.pythonanywhere.com,Yurii0050.pythonanywhere.com
export DJANGO_SECRET_KEY=change-this-to-a-long-random-secret
```

## 4. Prepare database, products, and static files

The repository includes a safe product fixture at:

```text
shop/fixtures/demo_products.json
```

It transfers categories and products without publishing local users, passwords, sessions, or orders.

```bash
python manage.py migrate
python manage.py loaddata demo_products
python manage.py collectstatic --noinput
```

## 5. Configure Web app

On the PythonAnywhere Web tab:

```text
Source code: /home/Yurii0050/zooshop
Working directory: /home/Yurii0050/zooshop
Virtualenv: /home/Yurii0050/.virtualenvs/zooshop-venv
```

Static files:

```text
URL: /static/
Directory: /home/Yurii0050/zooshop/staticfiles
```

Media files:

```text
URL: /media/
Directory: /home/Yurii0050/zooshop/media
```

## 6. WSGI file

Replace the PythonAnywhere WSGI file content with:

```python
import os
import sys

path = '/home/Yurii0050/zooshop'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zooshopnew.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Then press **Reload** on the Web tab.
