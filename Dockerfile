# Клиника «Здоровье» — единый образ: API + собранный SPA.
# Контекст сборки — корень репозитория (см. docker-compose.yml).

# ---------- Этап 1. Сборка клиента (React + Vite) ----------
FROM node:22-alpine AS client
WORKDIR /src
COPY ClientApp/package.json ClientApp/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY ClientApp/ ./
RUN npm run build

# ---------- Этап 2. Сборка и публикация API ----------
FROM mcr.microsoft.com/dotnet/sdk:9.0 AS api-build
WORKDIR /src
COPY Web3course/Web3course.csproj ./Web3course/
RUN dotnet restore ./Web3course/Web3course.csproj
COPY Web3course/ ./Web3course/
RUN dotnet publish ./Web3course/Web3course.csproj -c Release -o /app/publish /p:UseAppHost=false

# ---------- Этап 3. Runtime ----------
FROM mcr.microsoft.com/dotnet/aspnet:9.0 AS runtime
WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

ENV ASPNETCORE_URLS=http://+:8080 \
    ASPNETCORE_ENVIRONMENT=Production \
    DOTNET_RUNNING_IN_CONTAINER=true

COPY --from=api-build /app/publish ./
# Статика SPA кладётся в wwwroot: API отдаёт и её, и /api/*
COPY --from=client /src/dist ./wwwroot

EXPOSE 8080
ENTRYPOINT ["dotnet", "Web3course.dll"]
