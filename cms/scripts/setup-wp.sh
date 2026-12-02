#!/usr/bin/env bash
#
# Установка и наполнение WordPress для работы № 9.
# Запуск из папки cms:
#   docker compose run --rm --entrypoint bash cli /scripts/setup-wp.sh
#
# Скрипт идемпотентен: если сайт уже установлен и контент создан,
# повторный запуск ничего не задублирует.

set -euo pipefail

URL="${WP_URL:-http://localhost:8080}"
TITLE="${WP_TITLE:-Клиника «Здоровье»}"

echo "== 0. Проверка окружения =="
wp --info | sed -n '1,6p'

echo
echo "== 1. Установка WordPress =="
if wp core is-installed 2>/dev/null; then
	echo "WordPress уже установлен ($(wp option get siteurl))"
else
	wp core install \
		--url="$URL" \
		--title="$TITLE" \
		--admin_user="${WP_ADMIN_USER:-admin}" \
		--admin_password="${WP_ADMIN_PASSWORD:-admin}" \
		--admin_email="${WP_ADMIN_EMAIL:-admin@example.com}" \
		--skip-email
	echo "Готово: $URL/wp-admin (логин: ${WP_ADMIN_USER:-admin})"
fi

echo
echo "== 2. Язык и базовые настройки =="
wp language core install ru_RU --activate || echo "  ru_RU недоступен, остаётся en_US"
wp option update WPLANG ru_RU || true
wp option update blogdescription "Семейная клиника для всей семьи" || true
wp option update timezone_string "Europe/Moscow"
wp option update date_format "d.m.Y"
wp option update time_format "H:i"
wp option update start_of_week 1
wp option update default_comment_status closed || true
wp option update default_ping_status closed || true
wp rewrite structure '/%postname%/' --hard
wp rewrite flush --hard || true

echo
echo "== 3. Тема =="
wp theme install astra --activate || echo "  Astra недоступна, проверь сеть"
wp theme activate zdorovie-child
wp theme list --status=active --field=name

echo
echo "== 4. Плагины =="
wp plugin delete akismet hello 2>/dev/null || true
wp plugin install cyr2lat wordpress-seo contact-form-7 --activate || echo "  часть плагинов не установилась"

echo
echo "== 5. Демо-контент WordPress =="
IDS=$(wp post list --post_type=post,page --post_status=any --format=ids)
if [ -n "$IDS" ]; then
	wp post delete $IDS --force
fi

if [ -n "$(wp post list --post_type=page --name=uslugi --format=ids)" ]; then
	echo "Страницы уже созданы — пропускаю наполнение"
	wp option get show_on_front
	exit 0
fi

echo
echo "== 6. Услуги =="
USLUGI_ID=$(wp post create /seed/content/uslugi.html \
	--post_type=page --post_title="Услуги" --post_name=uslugi \
	--post_status=publish --menu_order=2 --porcelain)
echo "  Услуги: #$USLUGI_ID"

create_service() {
	local slug="$1" title="$2" file="$3" items="$4" image="$5" order="$6" id att
	id=$(wp post create "/seed/content/$file" \
		--post_type=page --post_title="$title" --post_name="$slug" \
		--post_status=publish --post_parent="$USLUGI_ID" --menu_order="$order" \
		--meta_input="{\"_zd_is_service\":\"1\",\"_zd_service_items\":\"$items\"}" \
		--porcelain)
	if [ -f "/seed/img/$image" ]; then
		att=$(wp media import "/seed/img/$image" --post_id="$id" --featured_image --porcelain)
		echo "  $title: #$id (фото #$att)"
	else
		echo "  $title: #$id (без фото)"
	fi
}

create_service "nevrologiya" "Неврология" "nevrologiya.html" \
	"Иглорефлексотерапия|Лечебные блокады|Плазмотерапия" "nevrologia.png" 1
create_service "ginekologiya" "Гинекология" "ginekologiya.html" \
	"Гинекологические манипуляции|Кольпоскопия|УЗИ в гинекологии|Маммография" "gynecology.jpg" 2
create_service "hirurgiya" "Хирургия" "hirurgiya.html" \
	"Лазерная хирургия|Лазерное удаление новообразований" "surgery.png" 3
create_service "detskaya-hirurgiya" "Детская хирургия" "detskaya-hirurgiya.html" \
	"Первичная консультация|Повторная консультация" "pediatricSurgery.png" 4

echo
echo "== 7. Врачи (свой тип записи doctor) =="
create_doctor() {
	local title="$1" spec="$2" image="$3" order="$4" file="$5" id att
	id=$(wp post create "/seed/content/$file" \
		--post_type=doctor --post_title="$title" --post_status=publish \
		--menu_order="$order" --porcelain)
	wp post meta update "$id" _zd_specialization "$spec" >/dev/null
	if [ -f "/seed/img/$image" ]; then
		att=$(wp media import "/seed/img/$image" --post_id="$id" --featured_image --porcelain)
		echo "  $title — $spec (#$id, фото #$att)"
	else
		echo "  $title — $spec (#$id)"
	fi
}

create_doctor "Иванов Дмитрий Сергеевич" "Врач-терапевт" "doctor-1.png" 1 "doctor-1.html"
create_doctor "Федорова Анна Игоревна" "Врач-кардиолог" "doctor-2.png" 2 "doctor-2.html"
create_doctor "Петрова Елена Михайловна" "Врач-невролог" "doctor-3.png" 3 "doctor-3.html"
create_doctor "Смирнов Алексей Владимирович" "Врач-педиатр" "doctor-4.png" 4 "doctor-4.html"
# У двух врачей фото в исходном проекте нет (ссылки на spec5/spec6 битые),
# их карточки показывают заглушку с инициалом — проверка устойчивости шаблона.
create_doctor "Смирнов Олег Владимирович" "Врач-хирург" "" 5 "doctor-5.html"
create_doctor "Фёдорова Ольга Николаевна" "Врач-офтальмолог" "" 6 "doctor-6.html"

echo
echo "== 8. Остальные страницы =="
VRACHI_ID=$(wp post create /seed/content/vrachi.html \
	--post_type=page --post_title="Врачи" --post_name=vrachi \
	--post_status=publish --menu_order=3 --porcelain)
echo "  Врачи: #$VRACHI_ID"

ZAPIS_ID=$(wp post create /seed/content/zapis.html \
	--post_type=page --post_title="Запись на приём" --post_name=zapis \
	--post_status=publish --menu_order=4 --porcelain)
echo "  Запись на приём: #$ZAPIS_ID"

CF7_ID=$(wp post list --post_type=wpcf7_contact_form --posts_per_page=1 --format=ids || true)
if [ -n "${CF7_ID:-}" ]; then
	sed "s|\[contact-form-7\]|[contact-form-7 id=\"$CF7_ID\"]|" /seed/content/kontakty.html > /tmp/kontakty.html
else
	cp /seed/content/kontakty.html /tmp/kontakty.html
fi
KONTAKTY_ID=$(wp post create /tmp/kontakty.html \
	--post_type=page --post_title="Контакты" --post_name=kontakty \
	--post_status=publish --menu_order=5 --porcelain)
echo "  Контакты: #$KONTAKTY_ID (форма CF7: ${CF7_ID:-нет})"

echo
echo "== 9. Главная страница =="
HOME_ID=$(wp post create /seed/content/home.html \
	--post_type=page --post_title="Главная" --post_name=home \
	--post_status=publish --menu_order=1 --porcelain)
wp option update show_on_front page
wp option update page_on_front "$HOME_ID"
echo "  Главная: #$HOME_ID"

echo
echo "== 10. Меню =="
MENU_ID=$(wp menu create "Главное меню" --porcelain)
wp menu item add-post "$MENU_ID" "$HOME_ID" --title="Главная"
wp menu item add-post "$MENU_ID" "$USLUGI_ID" --title="Услуги"
wp menu item add-post "$MENU_ID" "$VRACHI_ID" --title="Врачи"
wp menu item add-post "$MENU_ID" "$ZAPIS_ID" --title="Запись на приём"
wp menu item add-post "$MENU_ID" "$KONTAKTY_ID" --title="Контакты"
wp menu location assign "$MENU_ID" primary || wp menu location list

echo
echo "== 11. Права на загруженные файлы =="
chown -R www-data:www-data /var/www/html/wp-content/uploads 2>/dev/null || true

echo
echo "== 12. Итог =="
wp post list --post_type=page --fields=ID,post_name,post_title --format=table
wp post list --post_type=doctor --fields=ID,post_title --format=table
wp rewrite flush --hard || true
echo
echo "Сайт:    $URL"
echo "Админка: $URL/wp-admin"
