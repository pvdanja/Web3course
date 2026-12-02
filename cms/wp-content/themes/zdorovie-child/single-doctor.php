<?php
/**
 * Шаблон карточки врача (одиночная запись типа doctor).
 *
 * Ручная доработка к работе № 10: своя вёрстка вместо generic-шаблона Astra.
 */

defined( 'ABSPATH' ) || exit;

get_header();

$zd_spec = get_post_meta( get_the_ID(), '_zd_specialization', true );
?>
<div class="zd-wrap zd-doctor-single">
	<?php
	while ( have_posts() ) :
		the_post();
		?>
		<article class="zd-doctor-single__card">
			<div class="zd-doctor-single__photo">
				<?php if ( has_post_thumbnail() ) : ?>
					<?php the_post_thumbnail( 'large' ); ?>
				<?php else : ?>
					<span class="zd-doctor-stub"><?php echo esc_html( mb_substr( get_the_title(), 0, 1 ) ); ?></span>
				<?php endif; ?>
			</div>

			<div class="zd-doctor-single__body">
				<h1 class="zd-doctor-single__title"><?php the_title(); ?></h1>

				<?php if ( $zd_spec ) : ?>
					<p class="zd-doctor-spec"><?php echo esc_html( $zd_spec ); ?></p>
				<?php endif; ?>

				<div class="zd-doctor-single__text">
					<?php the_content(); ?>
				</div>

				<a class="zd-btn" href="<?php echo esc_url( home_url( '/zapis/' ) ); ?>">Записаться на приём</a>
			</div>
		</article>
	<?php endwhile; ?>
</div>
<?php
get_footer();
