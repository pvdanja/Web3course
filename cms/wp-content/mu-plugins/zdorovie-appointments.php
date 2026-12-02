<?php
/**
 * Plugin Name: Заявки на приём (Здоровье)
 * Description: Своя таблица заявок, форма записи на приём и список заявок в админке. Ручная доработка к работе № 10 — аналог AppointmentsController из работы № 7.
 * Version: 1.0.0
 * Author: Web3course
 *
 * MU-плагин: лежит в wp-content/mu-plugins, поэтому включается
 * автоматически и не отключается из админки.
 */

defined( 'ABSPATH' ) || exit;

define( 'ZD_APPOINTMENTS_DB_VERSION', '1.0.0' );

/**
 * Имя таблицы заявок (с префиксом сайта).
 */
function zd_appointments_table() {
	global $wpdb;

	return $wpdb->prefix . 'zd_appointments';
}

/**
 * Создание таблицы при первом запуске (аналог миграции EF Core).
 */
function zd_appointments_maybe_install() {
	if ( get_option( 'zd_appointments_db_version' ) === ZD_APPOINTMENTS_DB_VERSION ) {
		return;
	}

	global $wpdb;
	require_once ABSPATH . 'wp-admin/includes/upgrade.php';

	$table   = zd_appointments_table();
	$charset = $wpdb->get_charset_collate();

	dbDelta(
		"CREATE TABLE {$table} (
			id bigint(20) unsigned NOT NULL AUTO_INCREMENT,
			patient_name varchar(190) NOT NULL,
			patient_phone varchar(50) NOT NULL,
			service varchar(190) NOT NULL DEFAULT '',
			appointment_date date NOT NULL,
			status varchar(20) NOT NULL DEFAULT 'new',
			created_at datetime NOT NULL,
			PRIMARY KEY  (id),
			KEY created_at (created_at)
		) {$charset};"
	);

	update_option( 'zd_appointments_db_version', ZD_APPOINTMENTS_DB_VERSION );
}
add_action( 'init', 'zd_appointments_maybe_install' );

/**
 * Список услуг для выпадающего списка: страницы с мета-флагом _zd_is_service.
 */
function zd_service_choices() {
	$pages = get_posts(
		array(
			'post_type'      => 'page',
			'posts_per_page' => -1,
			'post_status'    => 'publish',
			'meta_key'       => '_zd_is_service',
			'meta_value'     => '1',
			'orderby'        => 'title',
			'order'          => 'ASC',
		)
	);

	$choices = array();
	foreach ( $pages as $page ) {
		$choices[ $page->post_title ] = $page->post_title;
	}

	return $choices;
}

/**
 * Шорткод [zdorovie_zapis] — форма записи на приём.
 */
function zd_appointment_form() {
	$sent     = isset( $_GET['zapis'] ) && 'ok' === $_GET['zapis'];
	$services = zd_service_choices();
	$today    = wp_date( 'Y-m-d' );

	ob_start();

	if ( $sent ) {
		echo '<div class="zd-notice" role="status">Спасибо! Заявка принята — мы перезвоним в течение 15 минут.</div>';
	}
	?>
	<form class="zd-form" method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" novalidate>
		<input type="hidden" name="action" value="zd_appointment">
		<?php wp_nonce_field( 'zd_appointment', 'zd_nonce' ); ?>

		<div class="zd-form__row">
			<label for="zd-name">Ваше имя</label>
			<input type="text" id="zd-name" name="patient_name" required minlength="2"
				pattern="[А-Яа-яЁёA-Za-z\s\-]+" placeholder="Иван Иванов">
			<span class="zd-form__hint">Только буквы, дефис и пробел.</span>
		</div>

		<div class="zd-form__row">
			<label for="zd-phone">Телефон</label>
			<input type="tel" id="zd-phone" name="patient_phone" required placeholder="+7 (999) 123-45-67">
			<span class="zd-form__hint">Не меньше 10 цифр.</span>
		</div>

		<div class="zd-form__row">
			<label for="zd-service">Услуга</label>
			<select id="zd-service" name="service">
				<option value="">— не выбрана —</option>
				<?php foreach ( $services as $service ) : ?>
					<option value="<?php echo esc_attr( $service ); ?>"><?php echo esc_html( $service ); ?></option>
				<?php endforeach; ?>
			</select>
		</div>

		<div class="zd-form__row">
			<label for="zd-date">Желаемая дата</label>
			<input type="date" id="zd-date" name="appointment_date" required min="<?php echo esc_attr( $today ); ?>">
		</div>

		<button type="submit" class="zd-form__submit">Записаться на приём</button>
	</form>
	<?php

	return ob_get_clean();
}
add_shortcode( 'zdorovie_zapis', 'zd_appointment_form' );

/**
 * Обработка отправки формы: проверка nonce, валидация, INSERT в свою таблицу.
 */
function zd_handle_appointment() {
	$back = wp_get_referer();

	if ( ! $back ) {
		$back = home_url( '/zapis/' );
	}

	if ( ! isset( $_POST['zd_nonce'] ) || ! wp_verify_nonce( $_POST['zd_nonce'], 'zd_appointment' ) ) {
		wp_die( 'Проверка формы не пройдена. Вернитесь назад и отправьте форму ещё раз.', 'Ошибка формы', array( 'response' => 400 ) );
	}

	$name    = isset( $_POST['patient_name'] ) ? sanitize_text_field( wp_unslash( $_POST['patient_name'] ) ) : '';
	$phone   = isset( $_POST['patient_phone'] ) ? sanitize_text_field( wp_unslash( $_POST['patient_phone'] ) ) : '';
	$service = isset( $_POST['service'] ) ? sanitize_text_field( wp_unslash( $_POST['service'] ) ) : '';
	$date    = isset( $_POST['appointment_date'] ) ? sanitize_text_field( wp_unslash( $_POST['appointment_date'] ) ) : '';

	$errors = array();

	if ( mb_strlen( $name ) < 2 ) {
		$errors[] = 'имя должно быть не короче 2 символов';
	}

	if ( strlen( preg_replace( '/\D/', '', $phone ) ) < 10 ) {
		$errors[] = 'в телефоне должно быть не меньше 10 цифр';
	}

	if ( ! preg_match( '/^\d{4}-\d{2}-\d{2}$/', $date ) ) {
		$errors[] = 'не выбрана дата приёма';
	}

	if ( ! empty( $errors ) ) {
		wp_die(
			'Проверьте данные: ' . esc_html( implode( ', ', $errors ) ) . '. <a href="' . esc_url( $back ) . '">Вернуться к форме</a>',
			'Проверка данных',
			array( 'response' => 422 )
		);
	}

	global $wpdb;

	$wpdb->insert(
		zd_appointments_table(),
		array(
			'patient_name'     => $name,
			'patient_phone'    => $phone,
			'service'          => $service,
			'appointment_date' => $date,
			'status'           => 'new',
			'created_at'       => current_time( 'mysql' ),
		),
		array( '%s', '%s', '%s', '%s', '%s', '%s' )
	);

	wp_safe_redirect( add_query_arg( 'zapis', 'ok', $back ) . '#zd-form' );
	exit;
}
add_action( 'admin_post_zd_appointment', 'zd_handle_appointment' );
add_action( 'admin_post_nopriv_zd_appointment', 'zd_handle_appointment' );

/**
 * Пункт меню «Заявки» в админке со счётчиком новых.
 */
function zd_appointments_menu() {
	global $wpdb;

	$table = zd_appointments_table();
	$count = (int) $wpdb->get_var( "SELECT COUNT(*) FROM {$table} WHERE status = 'new'" );

	$title = 'Заявки';
	if ( $count > 0 ) {
		$title .= ' <span class="awaiting-mod">' . $count . '</span>';
	}

	add_menu_page(
		'Заявки на приём',
		$title,
		'manage_options',
		'zd-appointments',
		'zd_appointments_page',
		'dashicons-calendar-alt',
		26
	);
}
add_action( 'admin_menu', 'zd_appointments_menu' );

/**
 * Страница со списком заявок.
 */
function zd_appointments_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		wp_die( 'Недостаточно прав.' );
	}

	global $wpdb;

	$table = zd_appointments_table();
	$rows  = $wpdb->get_results( "SELECT * FROM {$table} ORDER BY id DESC LIMIT 200" );
	?>
	<div class="wrap">
		<h1>Заявки на приём</h1>
		<p>
			Всего в базе: <strong><?php echo (int) $wpdb->get_var( "SELECT COUNT(*) FROM {$table}" ); ?></strong>.
			Таблица <code><?php echo esc_html( $table ); ?></code> создана своим плагином темы, а не плагином форм.
		</p>

		<?php if ( empty( $rows ) ) : ?>
			<p>Пока ни одной заявки. Отправьте форму на странице «Запись на приём».</p>
		<?php else : ?>
			<table class="widefat striped zd-admin-table">
				<thead>
					<tr>
						<th>ID</th>
						<th>Пациент</th>
						<th>Телефон</th>
						<th>Услуга</th>
						<th>Дата приёма</th>
						<th>Создана</th>
						<th>Статус</th>
					</tr>
				</thead>
				<tbody>
					<?php foreach ( $rows as $row ) : ?>
						<tr>
							<td><?php echo (int) $row->id; ?></td>
							<td><?php echo esc_html( $row->patient_name ); ?></td>
							<td><?php echo esc_html( $row->patient_phone ); ?></td>
							<td><?php echo esc_html( $row->service ); ?></td>
							<td><?php echo esc_html( mysql2date( 'd.m.Y', $row->appointment_date ) ); ?></td>
							<td><?php echo esc_html( mysql2date( 'd.m.Y H:i', $row->created_at ) ); ?></td>
							<td><span class="zd-status-new"><?php echo esc_html( $row->status ); ?></span></td>
						</tr>
					<?php endforeach; ?>
				</tbody>
			</table>
		<?php endif; ?>
	</div>
	<?php
}
