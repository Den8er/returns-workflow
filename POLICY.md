# Return desk · Политика возвратов

**EN** An illustrative online shop handles returns in a shared inbox. A support agent currently asks a supervisor about every request. The proposed process collects three fields once and assigns the next team immediately. The output is a routing decision. Refund execution and customer identity are outside this prototype.

**RU** В условном интернет-магазине поддержка согласует каждую заявку с руководителем. Предлагаемый процесс собирает три поля при обращении и сразу назначает ответственный отдел. Результат — решение о маршруте заявки. Выплата денег и идентификация покупателя находятся за рамками прототипа.

```mermaid
flowchart LR
    A["Customer · Покупатель"] --> B["Intake · Приём"]
    B --> C{"Valid fields? · Поля верны?"}
    C -->|No · Нет| B
    C -->|Yes · Да| D["Evaluate R1–R4 · Проверить R1–R4"]
    D --> E["Claims or operations · Проверка"]
    D --> F["Support · Отказ"]
    D --> G["Warehouse · Приём товара"]
```

| Priority / Приоритет | Condition / Условие | Decision / Решение | Owner / Ответственный |
|---|---|---|---|
| R1 | Damaged, any age / Повреждение при любом сроке | Review / Проверить | Claims / Претензии |
| R2 | Over 30 days / Более 30 дней | Decline / Отказать | Support / Поддержка |
| R3 | Opened or value ≥ $200 / Вскрыт или сумма ≥ $200 | Review / Проверить | Operations / Операционный отдел |
| R4 | Otherwise / Остальные случаи | Approve / Одобрить | Warehouse / Склад |

**Contract / Контракт** — `POST /decisions` accepts completed days since delivery, a positive integer amount in USD cents and one of three condition codes. First matching rule wins. / Принимает число полных дней после доставки, положительную сумму в центах USD и одно из трёх состояний. Срабатывает первое подходящее правило.

**Acceptance / Приёмка** — Given a sealed item on day 30 at $199.99, the warehouse receives R4. At $200.00, operations receives R3. A damaged item on day 31 goes to claims under R1. Invalid fields return HTTP 422. / Запечатанный товар на 30-й день за $199,99 идёт на склад по R4. При $200,00 применяется R3. Повреждённый товар на 31-й день идёт в отдел претензий по R1. Некорректные поля дают HTTP 422.

[Machine-readable contract / Контракт OpenAPI](docs/openapi.json) · [Executable acceptance tests / Приёмочные тесты](test_policy.py)
