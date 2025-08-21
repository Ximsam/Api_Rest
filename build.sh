set -o errexit

pip install -r requeriments.txt 

python manage.py collecstatic --noimput

python manage.py migrate