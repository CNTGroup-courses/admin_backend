# Полезные команды

Инициализирующая миграция лежит по пути 
```shell
./src/app/infrastructure/migrations/init-up.sql
```
Данные от админского аккаунта 
```
POST: http://127.0.0.1:8000/admins/admin_sign_in
```
```json
{
  "admin_login": "superadmin",
  "admin_password": "test25022026"
}
```
\
Создание виртуального окружения
```shell
py -m venv .venv
```
\
Запуск виртуального окружения
```shell
.\.venv\Scripts\Activate.ps1
```
\
Установка зависимостей
```shell
pip install -r requirements.txt
```
\
Запуск бекенда
```shell
uvicorn src.app.main:app --reload
```
\
Сохранение зависимостей
```shell
pip freeze > requirements.txt
```
\
Установка зависимостей из requirements.txt
```shell
python -m pip install -r requirements.txt -i https://pypi.org/simple
```