Start the django project

```
python -m venv venv
venv\Scripts\activate.bat
pip install django
django-admin startproject project .
python manage.py startapp contact
```

Configurar o git

```
git config --global user.name 'your name'
git config --global user.email 'your_email'
git config --global init.defaultBranch main
#Configure o .gitignore
git init
git add.
git commit -m 'Message'
git remote add origin URL_DO_GIT
```

Migrando a database do django

```
python manage.py makemigrations
python manage.py migrate
```

Criando e modificando a senha de um super usuario Django

```
python manage.py createsuperuser
python manage.py changepassword USERNAME
```
