# HW24 — Работа с кодировками и BOM-метками

Скрипт `Homework_24/app.py` находит все `.txt`-файлы в папке `Homework_24`,
определяет исходную кодировку по BOM-метке (`utf-8`, `utf-8-sig`, `utf-16-le`,
`utf-16-be`, `utf-32-le`, `utf-32-be`), декодирует содержимое и перезаписывает файл
в чистый UTF-8.

## Запуск

```bash
cd Homework_24
python3 app.py
```

## Файлы

- `Homework_24/app.py` — решение;
- `Homework_24/code/create_random_files.py` — генератор тестовых файлов;
- `Homework_24/0.txt` … `Homework_24/9.txt` — обработанные файлы.
