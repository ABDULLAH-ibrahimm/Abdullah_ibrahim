<?php
/**
 * Discounts page: discount.php?promo=...
 * Promotions are shown as tabs (by date) with their items.
 */
require_once __DIR__ . '/includes/db.php';

$promotions = db_query('SELECT id, start_date, end_date FROM Promotion ORDER BY start_date');

$promoId = get_id('promo');
$ids = array_map('intval', array_column($promotions, 'id'));
if ($promoId === null || !in_array($promoId, $ids, true)) {
    $promoId = $ids[0] ?? 0;
}

$items = db_query(
    'SELECT pi.description, pi.image, p.id AS product_id, p.name AS product_name
       FROM Promotion_Item pi
       JOIN Product p ON p.id = pi.product_id
      WHERE pi.promotion_id = ?
      ORDER BY pi.id',
    'i',
    [$promoId]
);

function promo_label(array $promo): string
{
    return date('j M', strtotime($promo['start_date'])) . ' – ' . date('j M Y', strtotime($promo['end_date']));
}

$pageTitle = 'Discounts';
$activeNav = 'discount';
require __DIR__ . '/includes/header.php';
?>
<nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="index.php">Home</a> <span>&rsaquo;</span> Discounts
</nav>

<h1 class="section-title">Discounts &amp; offers</h1>

<div class="tabs">
    <?php foreach ($promotions as $promo): ?>
        <a href="discount.php?promo=<?= (int) $promo['id'] ?>"
           class="<?= (int) $promo['id'] === $promoId ? 'active' : '' ?>"><?= e(promo_label($promo)) ?></a>
    <?php endforeach; ?>
</div>

<?php if (!$items): ?>
    <section class="panel empty"><p>There are no offers in this promotion.</p></section>
<?php else: ?>
    <div class="grid">
        <?php foreach ($items as $item): ?>
            <a class="tile promo" href="product.php?id=<?= (int) $item['product_id'] ?>">
                <img src="<?= e($item['image']) ?>" alt="">
                <h3><?= e($item['description']) ?></h3>
                <span><?= e($item['product_name']) ?></span>
            </a>
        <?php endforeach; ?>
    </div>
<?php endif; ?>
<?php require __DIR__ . '/includes/footer.php'; ?>
