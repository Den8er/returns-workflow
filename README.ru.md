# Решения по возвратам

[English](README.md) · [Русский](README.ru.md) · [Открыть демо](https://den8er.github.io/returns-workflow/?lang=ru)

От правил магазина до исполняемой таблицы решений. Для каждой заявки определяются правило и ответственный отдел.

[![Решения по возвратам](docs/preview-ru.png)](https://den8er.github.io/returns-workflow/?lang=ru)

## Запустить API решений

Из корня репозитория, Python 3.11. Создайте окружение командой `python -m venv .venv`. Активация в PowerShell — `.\.venv\Scripts\Activate.ps1`, в macOS/Linux — `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app:api
python -m pytest -q
```

Откройте `http://127.0.0.1:8000/docs` и отправьте в `POST /decisions` тело `{"days_since_delivery":30,"value_cents":19999,"condition":"sealed"}`. Ожидаемое правило — R4. [Контракт OpenAPI](docs/openapi.json).

## Как устроен проект

Проследите путь от [процесса и критериев приёмки](POLICY.md) до `app.py` и `test_policy.py`. Порядок правил определяет приоритет. Повреждение важнее срока возврата. Для запечатанного товара на 30-й день ответственный меняется ровно при $200. Браузерный калькулятор повторяет четыре правила локально.

В папке `docs/` находится статическая демонстрация на примерах. Для обработки собственных данных используйте Python-команду выше.

Denis Matskov · Специалист по Data Science и AI-тренер · [Портфолио](https://den8er.github.io/Den8er/?lang=ru)
