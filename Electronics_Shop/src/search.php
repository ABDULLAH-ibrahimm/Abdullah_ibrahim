<?php
/**
 * Search page: search.php?q=...
 * Finds products whose name contains the search text (case-insensitive).
 */
require_once __DIR__ . '/includes/db.php';

$products = [];
$q = mb_substr(trim((string) filter_input(INPUT_GET, 'q')), 0, 100);
if ($q !== '') {
    $like = '%' . addcslashes($q, '%_\\') . '%'; // escape LIKE wildcards
    $products = query_all('SELECT product_ID, name, description, price, sold, rating, image
                             FROM Product WHERE name LIKE ? ORDER BY name',
                          's', [$like]);
}

$pageTitle   = $q === '' ? 'Search' : 'Search: ' . $q;
$searchValue = $q;
require __DIR__ . '/includes/header.php';
?>
<nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="index.php">Home</a> <span>&rsaquo;</span> Search
</nav>

<?php if ($q === ''): ?>
    <section class="panel empty">
        <h1>Search products</h1>
        <p>Type part of a product name in the search box above.</p>
        <p class="muted">Try:
            <a href="search.php?q=samsung">samsung</a>,
            <a href="search.php?q=laptop">laptop</a>,
            <a href="search.php?q=gaming">gaming</a></p>
    </section>
<?php elseif (!$products): ?>
    <section class="panel empty">
        <h1>No products found</h1>
        <p>No product name matches &quot;<strong><?= e($q) ?></strong>&quot;. Check the spelling or try a shorter word.</p>
        <a class="btn" href="index.php">Back to home</a>
    </section>
<?php else: ?>
    <h1 class="section-title"><?= count($products) ?> result<?= count($products) === 1 ? '' : 's' ?> for &ldquo;<?= e($q) ?>&rdquo;</h1>
    <div class="grid">
        <?php foreach ($products as $product) { include __DIR__ . '/includes/product_card.php'; } ?>
    </div>
<?php endif; ?>
<?php require __DIR__ . '/includes/footer.php'; ?>
