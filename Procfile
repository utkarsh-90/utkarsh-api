release: python manage.py migrate --noinput
web: gunicorn utkarsh_panchal.wsgi --bind 0.0.0.0:$PORT --log-file -
