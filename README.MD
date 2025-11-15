Перед тем как запускать приложение перейдите в папку src

admin 
username = "admin"
password = "admin"

```bash
cd test_quest/src/

source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows```


pip install -r requirements.txt  # Скачайте библиотеки

python manage.py runserver # Запуск


python manage.py migrate # миграций
```

urls :

/ - Список меню
/admin/ - админ панель

