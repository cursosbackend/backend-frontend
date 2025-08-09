#!/usr/bin/env sh
set -e
cd /code

if [ -f "manage.py" ]; then
  echo "✔ Proyecto detectado. Aplicando migraciones..."
  python manage.py migrate --noinput
else
  echo "✖ No se encontró manage.py en /code."
  echo "   Crea el proyecto con:"
  echo "   docker-compose run --rm backend django-admin startproject app /code"
  exit 1
fi

# Servidor de desarrollo
python manage.py runserver 0.0.0.0:8000