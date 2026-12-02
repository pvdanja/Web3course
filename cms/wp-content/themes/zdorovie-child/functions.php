<?php
/**
 * Дочерняя тема «Здоровье» (родитель — Astra).
 *
 * Это и есть «доработка руками» из работы № 10: то, чего нельзя
 * добиться настройками в админке.
 *
 *  1. свой тип записи doctor (врачи) — отдельная сущность вместо страниц;
 *  2. мета-поле «Специализация» со своим мета-боксом, без ACF;
 *  3. шорткоды [zdorovie_services] и [zdorovie_doctors] — вывод сетки
 *     карточек из данных БД;
 *  4. шаблон single-doctor.php — карточка врача;
 *  5. свой CSS.
 */

defined( 'ABSPATH' ) || exit;

define( 'ZD_CHILD_VERSION', '1.0.0' );

/**
 * 1. Стили родительской темы Astra и дочерней темы.
 */
add_action(
	'wp_enqueue_scripts',
	function () {
		wp_enqueue_style(
			'zdorovie-child',
			get_stylesheet_uri(),
			array(),
			ZD_CHILD_VERSION
		);
		wp_enqueue_style(
			'zdorovie',
			get_stylesheet_directory_uri() . '/assets/css/zdorovie.css',
			array( 'zdorovie-child' ),
			ZD_CHILD_VERSION
		);
	},
	20
);

/**
 * 2. Свой тип записи «Врач».
 */
add_action(
	'init',
	function () {
		register_post_type(
			'doctor',
			array(
				'labels'       => array(
					'name'          => 'Врачи',
					'singular_name' => 'Врач',
					'menu_name'     => 'Врачи',
					'add_new'       => 'Добавить врача',
					'add_new_item'  => 'Новый врач',
					'edit_item'     => 'Редактировать врача',
					'view_item'     => 'Смотреть врача',
					'all_items'     => 'Все врачи',
					'search_items'  => 'Найти врача',
					'not_found'     => 'Врачи не найдены',
				),
				'public'        => true,
				// Архив отключён: страница «Врачи» (/vrachi/) — обычная страница
				// с шорткодом [zdorovie_doctors], иначе она перекрывается архивом CPT.
				'has_archive'   => false,
				'menu_icon'     => 'dashicons-businessperson',
				'menu_position' => 21,
				'supports'      => array( 'title', 'editor', 'thumbnail', 'excerpt', 'page-attributes' ),
				'rewrite'       => array( 'slug' => 'vrachi' ),
				'show_in_rest'  => true,
			)
		);
	}
);

/**
 * 3. Мета-бокс «Специализация» для врача (аналог поля в БД, но без плагинов).
 */
add_action(
	'add_meta_boxes',
	function () {
		add_meta_box(
			'zd_doctor_spec',
			'Специализация',
			function ( $post ) {
				$value = get_post_meta( $post->ID, '_zd_specialization', true );
				wp_nonce_field( 'zd_doctor_spec', 'zd_doctor_spec_nonce' );
				printf(
					'<label for="zd_specialization" class="screen-reader-text">Специализация</label>
					<input type="text" id="zd_specialization" name="zd_specialization" value="%s" style="width:100%%" placeholder="Например, врач-кардиолог">',
					esc_attr( $value )
				);
			},
			'doctor',
			'side'
		);
	}
);

add_action(
	'save_post_doctor',
	function ( $post_id ) {
		if ( ! isset( $_POST['zd_doctor_spec_nonce'] ) ) {
			return;
		}
		if ( ! wp_verify_nonce( $_POST['zd_doctor_spec_nonce'], 'zd_doctor_spec' ) ) {
			return;
		}
		if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) {
			return;
		}
		if ( ! current_user_can( 'edit_post', $post_id ) ) {
			return;
		}
		$spec = isset( $_POST['zd_specialization'] ) ? sanitize_text_field( wp_unslash( $_POST['zd_specialization'] ) ) : '';
		update_post_meta( $post_id, '_zd_specialization', $spec );
	}
);

/**
 * Карточка врача — общая разметка для сетки и архива.
 *
 * @param int $post_id ID записи типа doctor.
 * @return string HTML.
 */
function zd_doctor_card( $post_id ) {
	$spec = get_post_meta( $post_id, '_zd_specialization', true );
	$link = get_permalink( $post_id );

	$html  = '<article class="zd-doctor-card">';
	$html .= '<a class="zd-doctor-photo" href="' . esc_url( $link ) . '">';
	if ( has_post_thumbnail( $post_id ) ) {
		$html .= get_the_post_thumbnail( $post_id, 'medium_large', array( 'alt' => esc_attr( get_the_title( $post_id ) ) ) );
	} else {
		$html .= '<span class="zd-doctor-stub">' . esc_html( mb_substr( get_the_title( $post_id ), 0, 1 ) ) . '</span>';
	}
	$html .= '</a>';
	$html .= '<h3 class="zd-doctor-name"><a href="' . esc_url( $link ) . '">' . esc_html( get_the_title( $post_id ) ) . '</a></h3>';
	if ( $spec ) {
		$html .= '<p class="zd-doctor-spec">' . esc_html( $spec ) . '</p>';
	}
	$html .= '</article>';

	return $html;
}

/**
 * 4. Шорткод [zdorovie_doctors count="6"] — сетка врачей.
 */
add_shortcode(
	'zdorovie_doctors',
	function ( $atts ) {
		$atts = shortcode_atts( array( 'count' => 12 ), $atts, 'zdorovie_doctors' );

		$query = new WP_Query(
			array(
				'post_type'      => 'doctor',
				'posts_per_page' => (int) $atts['count'],
				'orderby'        => array( 'menu_order' => 'ASC', 'title' => 'ASC' ),
			)
		);

		if ( ! $query->have_posts() ) {
			return '<p class="zd-empty">Врачи пока не добавлены.</p>';
		}

		$html = '<div class="zd-doctors-grid">';
		while ( $query->have_posts() ) {
			$query->the_post();
			$html .= zd_doctor_card( get_the_ID() );
		}
		wp_reset_postdata();

		return $html . '</div>';
	}
);

/**
 * 5. Шорткод [zdorovie_services] — сетка услуг из дочерних страниц раздела «Услуги».
 *
 * Пункты услуги хранятся в мета-поле _zd_service_items через разделитель «|»,
 * как отдельная таблица ServiceItems в самописном проекте.
 */
add_shortcode(
	'zdorovie_services',
	function ( $atts ) {
		$atts   = shortcode_atts( array( 'parent' => 'uslugi' ), $atts, 'zdorovie_services' );
		$parent = get_page_by_path( $atts['parent'] );

		if ( ! $parent ) {
			return '<p class="zd-empty">Раздел «Услуги» не найден.</p>';
		}

		$services = get_pages(
			array(
				'parent'      => $parent->ID,
				'sort_column' => 'menu_order,post_title',
			)
		);

		if ( empty( $services ) ) {
			return '<p class="zd-empty">Услуги пока не добавлены.</p>';
		}

		$html = '<div class="zd-services-grid">';
		foreach ( $services as $service ) {
			$items = get_post_meta( $service->ID, '_zd_service_items', true );

			$html .= '<a class="zd-service-card" href="' . esc_url( get_permalink( $service ) ) . '">';
			if ( has_post_thumbnail( $service->ID ) ) {
				$html .= '<span class="zd-service-card__image">' . get_the_post_thumbnail( $service->ID, 'medium_large', array( 'alt' => esc_attr( get_the_title( $service ) ) ) ) . '</span>';
			}
			$html .= '<span class="zd-service-title">' . esc_html( get_the_title( $service ) ) . '</span>';
			if ( $items ) {
				$html .= '<ul class="zd-service-items">';
				foreach ( array_filter( array_map( 'trim', explode( '|', $items ) ) ) as $item ) {
					$html .= '<li>' . esc_html( $item ) . '</li>';
				}
				$html .= '</ul>';
			}
			$html .= '</a>';
		}

		return $html . '</div>';
	}
);
