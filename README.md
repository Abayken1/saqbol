<p align="center">
  <img src="docs/banner.png" alt="SaqBol — «Нужна только твоя карта» = до 7 лет" width="820">
</p>

<h1 align="center">SaqBol · Сақ бол</h1>

<p align="center">
  <b>Ловим вербовку студентов в дропперы до того, как они отдали карту.</b><br>
  «Сақ бол» по-казахски значит «будь осторожен».
</p>

<p align="center">
  <a href="https://claude.ai/artifact/CbimKDexoU8FYFzVbDMnpH"><b>Открыть сервис</b></a> ·
  <a href="docs/SaqBol_ORTAQ2026_presentation.pdf">Презентация (PDF)</a> ·
  <a href="docs/algorithm.md">Алгоритм</a> ·
  <a href="docs/survey.md">Опрос 125 студентов</a>
</p>

<p align="center">
  <a href="https://github.com/Abayken1/saqbol/actions/workflows/tests.yml"><img src="https://github.com/Abayken1/saqbol/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <img src="https://img.shields.io/badge/языки-Қазақша%20·%20Русский%20·%20English-00a3c7" alt="languages">
  <img src="https://img.shields.io/badge/сервер-не%20нужен-03202a" alt="no server">
  <img src="https://img.shields.io/badge/license-MIT-ffc20e" alt="MIT">
</p>

---

## Проблема

С 16 сентября 2025 года передача карты, счёта или доступа к ним — уголовное преступление: **ст. 232-1 УК РК, до 7 лет лишения свободы**. Но вербовка продолжается:

- около **1 100** дел о дропперстве за январь–сентябрь 2026 года — **75,6%** всех экономических преступлений в Казахстане;
- **74%** фигурантов оконченных дел — молодёжь 18–29 лет (159 из 214);
- в нашем опросе **125 студентов**: **28,8%** уже предлагали такую «подработку», а **64%** не знают, что за неё грозит до 7 лет.

Банки и полиция включаются в конце цепочки — когда деньги уже прошли, а студент стал соучастником. SaqBol работает в самом начале: в момент, когда студент читает объявление.

## Что умеет

| | |
|---|---|
| **Проверка** | Вставьте текст вакансии или сообщения — получите риск 0–100, подсвеченные признаки схемы с цитатами и объяснение по ст. 232-1 УК РК. Ниже — что делать сейчас и готовый текст отказа. |
| **«Я отдал карту»** | 5 шагов на сегодня и черновик обращения в банк и полицию. По разъяснению Генпрокуратуры, добровольное сообщение может освободить от ответственности. |
| **Курс за 5 минут** | 5 карточек, тест из 7 вопросов и сертификат для куратора. |
| **Панель для вуза** | Обезличенная статистика: сколько проверок, какие схемы встречаются чаще, кто прошёл курс. В прототипе — на демо-данных. |

Интерфейс и проверка работают на **казахском, русском и английском**: одно и то же объявление на трёх языках получает одинаковую оценку.

## Скриншоты

<p align="center">
  <img src="docs/screenshots/desktop-check-ru.png" alt="Проверка объявления: риск 100 из 100" width="820">
</p>

<p align="center">
  <img src="docs/screenshots/mobile-check.png" alt="Проверка на телефоне" width="250">
  <img src="docs/screenshots/mobile-help.png" alt="Я отдал карту" width="250">
  <img src="docs/screenshots/mobile-learn.png" alt="Курс за 5 минут" width="250">
</p>

<details>
<summary>Казахский и английский интерфейс, панель для вуза</summary>

<img src="docs/screenshots/desktop-check-kk.png" alt="Қазақша" width="820">
<img src="docs/screenshots/desktop-check-en.png" alt="English" width="820">
<img src="docs/screenshots/desktop-campus.png" alt="Панель для вуза" width="820">
</details>

## Как устроено

Объяснимый алгоритм, а не «чёрный ящик»:

```
текст объявления → 32 признака в 10 группах → веса, пределы и сочетания → риск 0–100 + цитаты + что делать
```

- Признаки ищут смысл, а не одно слово: «принять перевод и отправить дальше», «скажи банку, что это от друзей», «оформи ИП на себя», «USDT-арбитраж».
- Сильные признаки сразу дают не меньше 50 баллов, опасные сочетания добавляют баллы, а признаки честной вакансии (трудовой договор, собеседование по адресу) снижают риск.
- Подробнее — в [docs/algorithm.md](docs/algorithm.md).

**Приватность.** Проверка идёт прямо в браузере, текст никуда не отправляется. AI-разбор (второе мнение языковой модели) включается только по кнопке и только в версии на Claude.

## Запуск

Сервис — один файл [`index.html`](index.html) без зависимостей и сервера.

- **Онлайн:** https://claude.ai/artifact/CbimKDexoU8FYFzVbDMnpH (с AI-разбором)
- **GitHub Pages:** https://abayken1.github.io/saqbol/
- **Локально:** скачайте `index.html` и откройте его в браузере.

## Тесты

Регрессионные тесты проверяют, что схемы на трёх языках получают ≥ 50 баллов, а честные вакансии и уведомления банка — ≤ 15. Они запускаются на каждый коммит через GitHub Actions.

```bash
pip install pytest playwright
playwright install chromium
pytest -q tests
```

## Структура

```
index.html                 сервис целиком: интерфейс, алгоритм, тексты на 3 языках
tests/test_engine.py       регрессионные тесты алгоритма
docs/algorithm.md          как считается риск
docs/survey.md             итоги опроса 125 студентов
docs/SaqBol_ORTAQ2026_presentation.pdf
docs/screenshots/          скриншоты интерфейса
.github/workflows/         автозапуск тестов
```

## Что дальше

| Когда | Что |
|---|---|
| Декабрь 2026 | Финал ORTAQ, пилот в KIMEP: QR-код в чатах потоков, курс в часы кураторов |
| Январь–февраль 2027 | Telegram-бот: переслал подозрительное сообщение — получил оценку; пилот в АУЭС |
| Весна 2027 | Классификатор на размеченных объявлениях, партнёрство с банком |
| Сентябрь 2027 | Курс в адаптации первокурсников 3+ вузов Алматы |

По просьбам из опроса: проверка скриншотов, ссылок и реквизитов, кнопка «Поделиться с другом», больше реальных кейсов.

## Источники

МВД РК (gov.kz, 16.09.2025) · finprom.kz через bank.kz (2026) · депутатский запрос, Newtimes.kz (07.10.2026) · АФМ РК (gov.kz, 11.07.2026) · Генпрокуратура РК через Lada.kz (29.06.2026) · Верховный суд РК через Tengrinews (08.01.2025) · собственный опрос (ноябрь 2026).

## Автор

**Абай Кенжетай** — KIMEP University, Finance, 1 курс. Проект для конкурса студенческих проектов **ORTAQ 2026** (АУЭС), направление «Цифровая безопасность».

---

> SaqBol не является юридической консультацией. Если вы уже передали карту — заблокируйте доступ в приложении банка, позвоните в банк и сообщите в полицию: **102**.

<p align="center"><b>Сақ бол — дроппер болма!</b></p>

<details>
<summary>English summary</summary>

SaqBol is a free, serverless web tool that helps students in Kazakhstan spot money-mule ("dropper") recruitment before they hand over their bank card. Paste a job ad or message and get a 0–100 risk score, highlighted red flags with quotes, a legal explanation (Article 232-1 of the Criminal Code) and next steps. It also includes an "I already gave my card" action plan, a 5-minute course with a certificate, and an anonymised dashboard for universities. Works in Kazakh, Russian and English; text never leaves the device. Built for the ORTAQ 2026 student project competition. MIT licensed.
</details>
