<?php
/**
 * Search page: search.php?q=...
 * Finds products whose name contains the search text (case-insensitive).
 */
require_once __DIR__ . '/includes/db.php';

$q = $_GET['q'] ?? '';
$q = is_string($q) ? trim($q) : '';
$q = mb_substr($q, 0, 100);          // validation: at most 100 characters

$results = [];
if ($q !== '') {
    // Escape LIKE wildcards so % and _ are searched as normal text.
    $like = '%' . addcslashes($q, '%_\\') . '%';
    $results = db_query(
        'SELECT id, name, description, price, sold, rating, image
           FROM Product
          WHERE name LIKE ?
          ORDER BY name',
        's',
        [$like]
    );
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
<?php elseif (!$results): ?>
    <div class="page-head"><div>
        <h1>Results for &ldquo;<?= e($q) ?>&rdquo;</h1>
    </div></div>
    <section class="panel empty">
        <h2>No products found</h2>
        <p>No product name matches &ldquo;<?= e($q) ?>&rdquo;. Check the spelling or try a shorter word.</p>
        <a class="btn" href="index.php">Back to home</a>
    </section>
<?php else: ?>
    <div class="page-head"><div>
        <h1>Results for &ldquo;<?= e($q) ?>&rdquo;</h1>
        <p class="muted"><?= count($results) ?> products found</p>
    </div></div>
    <div class="grid">
        <?php foreach ($results as $product) { include __DIR__ . '/includes/product_card.php'; } ?>
    </div>
<?php endif; ?>
<?php require __DIR__ . '/includes/footer.php'; ?>
