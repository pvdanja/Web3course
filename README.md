# Клиника «Здоровье» — веб-приложение

Учебный проект: сайт семейной клиники с каталогом услуг, карточками врачей и записью
на приём. Приложение состоит из SPA на React, REST API на ASP.NET Core и базы PostgreSQL;
разворачивается одной командой через Docker Compose.

| Часть | Технологии | Папка |
|---|---|---|
| Клиент | React 19, Vite 8, React Router | `ClientApp/` |
| Сервер | ASP.NET Core 9, EF Core 9 | `Web3course/` |
| Тесты | xUnit, WebApplicationFactory (24 теста) | `Web3course.Tests/` |
| CMS-вариант сайта (работы 9–10) | WordPress, MariaDB | `cms/` |
| БД для Docker | PostgreSQL 16 | том `pgdata` |

---

## 1. Быстрый старт (Docker)

**Требуется:** Docker Desktop 4.x (Windows/macOS) или Docker Engine + Compose v2 (Linux).
Ничего другого устанавливать не нужно: .NET, Node.js и PostgreSQL живут внутри контейнеров.

```bash
git clone <адрес-репозитория> Web3course
cd Web3course
docker compose up -d --build
```

Сайт: **http://localhost:8080**

Первая сборка занимает от нескольких десятков секунд (если базовые образы уже скачаны)
до 3–5 минут (когда Docker впервые скачивает `node:22-alpine`, `dotnet/sdk:9.0`,
`dotnet/aspnet:9.0` и `postgres:16-alpine`), повторный запуск — секунды. Готовность
проверяется командой:

```bash
docker compose ps
```

У сервиса `web` должно быть `Up (healthy)`.

### Что происходит при первом запуске

1. **Сборка клиента.** В контейнере `node:22-alpine` выполняется `npm ci` и `npm run build` —
   получается папка `dist` со статикой SPA.
2. **Сборка API.** В `mcr.microsoft.com/dotnet/sdk:9.0` выполняется `dotnet restore` и
   `dotnet publish -c Release`.
3. **Финальный образ.** На базе `mcr.microsoft.com/dotnet/aspnet:9.0` собирается один образ:
   API + статика SPA, положенная в `wwwroot`. Поэтому и страницы, и `/api/*` отдаёт один процесс.
4. **База.** Поднимается `postgres:16-alpine` с томом `pgdata` и healthcheck `pg_isready`.
5. **Инициализация схемы.** API стартует только после готовности БД, применяет миграции
   EF Core и заполняет справочники (4 услуги, 6 врачей), если база пуста.

---

## 2. Проверка работоспособности

```bash
# статус контейнеров (web должен быть healthy)
docker compose ps

# API отвечает JSON
curl -s http://localhost:8080/api/services

# коды ответов страниц и API
curl -s -o /dev/null -w "  /            -> %{http_code}\n" http://localhost:8080/
curl -s -o /dev/null -w "  /api/services -> %{http_code}\n" http://localhost:8080/api/services
curl -s -o /dev/null -w "  /api/doctors  -> %{http_code}\n" http://localhost:8080/api/doctors
curl -s -o /dev/null -w "  /services/neurology -> %{http_code}\n" http://localhost:8080/services/neurology
```

Ожидается: все четыре запроса — `200`; `/api/services` возвращает массив из четырёх услуг
с полями `slug`, `title`, `items`, `methods`.

В браузере:

- `http://localhost:8080/` — главная страница;
- `http://localhost:8080/services` — каталог услуг;
- `http://localhost:8080/services/neurology` — карточка услуги (проверяет SPA-фолбэк);
- `http://localhost:8080/specialists` — врачи.

---

## 3. Остановка и удаление

```bash
docker compose stop        # остановить, данные сохраняются
docker compose up -d       # снова запустить
docker compose down        # удалить контейнеры и сеть, данные в томе остаются
docker compose down -v     # удалить вместе с базой (полный сброс)
```

Полный сброс и повторная инициализация (проверка «с нуля»):

```bash
docker compose down -v
docker compose up -d --build
```

---

## 4. Настройки

Параметры берутся из переменных окружения или файла `.env` в корне (в git не попадает):

| Переменная | По умолчанию | Назначение |
|---|---|---|
| `WEB_PORT` | `8080` | внешний порт сайта |
| `DB_NAME` | `clear_mind_db` | имя базы |
| `DB_USER` | `postgres` | пользователь БД |
| `DB_PASSWORD` | `postgres` | пароль БД |

Пример `.env`:

```
WEB_PORT=8081
DB_PASSWORD=strong-password
```

Порт БД наружу не публикуется: база доступна только внутри сети Docker.

---

## 5. Логи и отладка

```bash
docker compose logs -f web     # логи API: миграции, сид, запросы EF Core
docker compose logs -f db      # логи PostgreSQL
docker compose exec db psql -U postgres -d clear_mind_db -c '\dt'   # таблицы
```

---

## 6. Запуск без Docker (для разработки)

Нужны .NET SDK 9, Node.js 20+ и PostgreSQL.

```bash
# 1. база (если нет локальной)
docker run --name pg-dev -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=clear_mind_db \
  -p 5432:5432 -d postgres:16

# 2. API (http://localhost:5200)
dotnet run --project Web3course --launch-profile http

# 3. клиент с горячей перезагрузкой (http://localhost:5173)
cd ClientApp
npm install
npm run dev
```

В dev-режиме Vite проксирует `/api` на бэкенд (адрес задан в `ClientApp/vite.config.js`).

---

## 7. Тесты

```bash
dotnet test Web3course.Tests/Web3course.Tests.csproj
```

24 теста: 12 unit-тестов валидации и 12 тестов API (приложение поднимается в памяти,
PostgreSQL не требуется). Подробности — в отчёте по работам № 11–12.

---

## 8. Проверка инструкции на практике

Инструкция из раздела 1 проверена 02.12.2026 на Windows 11: Docker Engine 29.2.0,
Docker Compose v5.0.2. Проверялся сценарий «другая машина»: контейнеры, том и образ
удалены, затем сборка выполнена заново без кеша слоёв.

| Шаг | Команда | Результат |
|---|---|---|
| 1 | `docker compose down -v --rmi local` | 1 с; удалены контейнеры, том `pgdata`, образ `zdorovie-app-web` |
| 2 | `docker compose build --no-cache web` | 24 с; клиент собран (`npm ci` + `vite build`), API опубликован |
| 3 | `docker compose up -d` | 5 с; `db` — `Up (healthy)`, `web` — `Up (healthy)` |
| 4 | `docker compose ps` | оба сервиса `healthy` |
| 5 | `curl /` | `200`, HTML SPA (5,5 КБ) |
| 6 | `curl /api/services` | `200`, JSON с 4 услугами (7 КБ) |
| 7 | `curl /api/doctors` | `200`, JSON с 6 врачами |
| 8 | `curl /services/neurology` | `200` — сработал фолбэк на `index.html` |
| 9 | `psql -c '…'` внутри `db` | `Services = 4`, `Doctors = 6`, `__EFMigrationsHistory = 1` |
| 10 | `.env` с `WEB_PORT=8081`, затем `up -d` | `200` на `http://localhost:8081`, порт 8080 закрыт; после удаления `.env` снова 8080 |
| 11 | `docker compose logs web` | `Applying migration '20261025151407_InitialCreate'`, `Application started` |

Итог: полный цикл «удалить всё → собрать → поднять → проверить» занял **30 секунд**,
ручных шагов (создать базу, выполнить миграции, засеять данные) не потребовалось.

Дополнительно: размер образа `zdorovie-app-web` — **358 МБ**, потребление памяти
в работе — около **60 МБ** у приложения и **36 МБ** у PostgreSQL.

Скриншоты работающего приложения из контейнера: `docs/screenshots-w13/`
(главная, каталог услуг, карточка услуги, специалисты).

---

## 9. Устройство и принятые решения

- **Один образ на приложение.** SPA собирается на этапе сборки и кладётся в `wwwroot`;
  ASP.NET Core отдаёт и статику, и API с одного origin — не нужен ни второй контейнер,
  ни CORS, ни nginx.
- **Миграции при старте.** `Database.Migrate()` вызывается в `Program.cs` — это позволяет
  поднимать приложение «с нуля» без ручных команд. В тестах (InMemory) шаг пропускается.
- **Данные — в томе.** `pgdata` переживает `docker compose down`; удаляется только `down -v`.
- **Healthcheck.** `web` проверяется запросом к `/api/services`, `db` — `pg_isready`;
  `web` стартует после `db` (`depends_on: condition: service_healthy`).

### Структура репозитория

```
Dockerfile                    многоэтапная сборка: клиент → API → runtime
docker-compose.yml            приложение + PostgreSQL
.dockerignore                 что не попадает в контекст сборки
ClientApp/                    React SPA
Web3course/                   ASP.NET Core API (контроллеры, EF Core, миграции)
Web3course.Tests/             xUnit-тесты
cms/                          вариант сайта на WordPress (работы № 9–10)
docs/                         отчёты, скриншоты, замеры Lighthouse
```

---

## 10. Публикация в интернете (кратко)

Локальный стенд и продакшен отличаются немногим:

1. **Сервер.** VPS с Linux и Docker: клонировать репозиторий и выполнить
   `docker compose up -d --build`.
2. **Домен.** A-запись домена указывает на IP сервера.
3. **HTTPS.** Перед контейнером ставится reverse proxy с автоматическим сертификатом,
   например Caddy:

   ```
   example.com {
       reverse_proxy 127.0.0.1:8080
   }
   ```

4. **Порты и доступ.** Наружу открываются только 80/443; приложение слушает
   `127.0.0.1:8080` (`ports: ["127.0.0.1:8080:8080"]`), PostgreSQL наружу не публикуется.
5. **Секреты.** Пароль БД — в `.env` на сервере, не в git.
6. **Резервные копии.** `docker compose exec db pg_dump -U postgres clear_mind_db > backup.sql`
   по расписанию.
7. **Обновление.** `git pull && docker compose up -d --build` — миграции применяются при старте.
8. **Продвижение.** Базовые SEO-факторы уже настроены (title, description, `lang`, robots.txt,
   WebP, Core Web Vitals); дальше — sitemap, регистрация в поисковых системах, аналитика.

---

## 11. Если что-то не работает

| Симптом | Причина и решение |
|---|---|
| `docker: command not found` / `error during connect` | Docker Desktop не запущен — запустить и дождаться статуса Engine running |
| `port is already allocated` | порт 8080 занят: задать `WEB_PORT=8081` в `.env` и перезапустить |
| `web` перезапускается, в логах `Npgsql` | база не готова: подождать healthcheck или посмотреть `docker compose logs db` |
| Открывается белая страница | проверить, что образ собран целиком: `docker compose build --no-cache web` |
| Нужно начать с чистого листа | `docker compose down -v`, затем `up -d --build` |
