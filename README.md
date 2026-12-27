# py-homework

Домашние задания по Python. Каждое задание находится в отдельной ветке.

## Ветки с заданиями

- [`hw22`](https://github.com/AnatoliyVM/py-homework/tree/hw22) — Сделать из субтитров нормальный текст

## Как добавить новое домашнее задание

```bash
# перейти на чистую основу и создать ветку задания
git checkout main
git checkout -b hw23

# добавить файлы решения в папку Homework_23
mkdir Homework_23
# ... скопировать туда файлы ...

# закоммитить и отправить в GitHub
git add Homework_23 README.md
git commit -m "HW23: название задания"
git push -u origin hw23
```

После отправки решение доступно по ссылке:

```
https://github.com/AnatoliyVM/py-homework/tree/hw23
```
