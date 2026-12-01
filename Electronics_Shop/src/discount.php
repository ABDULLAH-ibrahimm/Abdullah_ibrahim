<?php
/**
 * Discounts page: discount.php?promo=...
 * Promotions are shown as tabs (by date) with their items.
 */
require_once __DIR__ . '/includes/db.php';

$promotions = query_all('SELECT promotion_ID, `from`, `to` FROM Promotion ORDER BY `from`');

$promoId = get_id('promo');
$ids = array_map('intval', array_column($promotions, 'promotion_ID'));
if ($promoId === null || !in_array($promoId, $ids, true)) {
    $promoId = $ids[0] ?? 0;
}

$items = query_all(
    'SELECT pi.description, pi.image, p.product_ID, p.name AS product_name
       FROM Promotion_Item pi
       JOIN Product p ON p.product_ID = pi.product_id
      WHERE pi.promotion_ID = ?
      ORDER BY pi.Item_no',
    'i',
    [$promoId]
);

function promo_label(array $promo): string
{
    return date('j M', strtotime($promo['from'])) . ' – ' . date('j M Y', strtotime($promo['to']));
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
        <a href="discount.php?promo=<?= (int) $promo['promotion_ID'] ?>"
           class="<?= (int) $promo['promotion_ID'] === $promoId ? 'active' : '' ?>"><?= e(promo_label($promo)) ?></a>
    <?php endforeach; ?>
</div>

<?php if (!$items): ?>
    <section class="panel empty"><p>There are no offers in this promotion.</p></section>
<?php else: ?>
    <div class="grid">
        <?php foreach ($items as $item): ?>
            <a class="tile promo" href="product.php?id=<?= (int) $item['product_ID'] ?>">
                <img src="<?= e($item['image']) ?>" alt="">
                <h3><?= e($item['description']) ?></h3>
                <span><?= e($item['product_name']) ?></span>
            </a>
        <?php endforeach; ?>
    </div>
<?php endif; ?>
<?php require __DIR__ . '/includes/footer.php'; ?>
