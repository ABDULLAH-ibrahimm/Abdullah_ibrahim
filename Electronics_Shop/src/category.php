<?php
/**
 * Category page: category.php?id=...
 * Shows every product of the selected category as cards.
 */
require_once __DIR__ . '/includes/db.php';

$id = get_id();
$category = $id === null ? null
    : query_one('SELECT category_ID, name, image FROM Category WHERE category_ID = ?', 'i', [$id]);

if ($category === null) {
    not_found('Category not found', 'The category you are looking for does not exist.');
}

$products = query_all(
    'SELECT product_ID, name, description, price, sold, rating, image
       FROM Product
      WHERE category_ID = ?
      ORDER BY product_ID',
    'i',
    [$category['category_ID']]
);

$pageTitle = $category['name'];
$activeNav = 'cat' . $category['category_ID'];
require __DIR__ . '/includes/header.php';
?>
<nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="index.php">Home</a> <span>&rsaquo;</span> <?= e($category['name']) ?>
</nav>

<div class="page-head">
    <img src="<?= e($category['image']) ?>" alt="">
    <div>
        <h1><?= e($category['name']) ?></h1>
        <p class="muted"><?= count($products) ?> products found</p>
    </div>
</div>

<?php if (!$products): ?>
    <section class="panel empty"><p>There are no products in this category yet.</p></section>
<?php else: ?>
    <div class="grid">
        <?php foreach ($products as $product) { include __DIR__ . '/includes/product_card.php'; } ?>
    </div>
<?php endif; ?>
<?php require __DIR__ . '/includes/footer.php'; ?>
