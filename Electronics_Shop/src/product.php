<?php
/**
 * Product information page: product.php?id=...
 * Name, image gallery, price, saving, rating, description and
 * specifications (when the product has any).
 */
require_once __DIR__ . '/includes/db.php';

$id = get_id();
$product = $id === null ? null : db_query_one(
    'SELECT p.id, p.name, p.description, p.price, p.sold, p.rating, p.image,
            c.id AS category_id, c.name AS category_name
       FROM Product p
       JOIN Category c ON c.id = p.category_id
      WHERE p.id = ?',
    'i',
    [$id]
);

if ($product === null) {
    not_found('Product not found', 'The product you are looking for does not exist.');
}

$gallery = db_query('SELECT url FROM image WHERE product_id = ? ORDER BY id', 'i', [$product['id']]);

$specs = db_query(
    'SELECT s.name, ps.value
       FROM Product_Specification ps
       JOIN Specification s ON s.id = ps.specification_id
      WHERE ps.product_id = ?
      ORDER BY s.id',
    'i',
    [$product['id']]
);

$images    = array_merge([$product['image']], array_column($gallery, 'url'));
$salePrice = $product['sold'] !== null ? (float) $product['sold'] : (float) $product['price'];
$saving    = (float) $product['price'] - $salePrice;

$pageTitle = $product['name'];
$activeNav = 'cat' . $product['category_id'];
require __DIR__ . '/includes/header.php';
?>
<nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="index.php">Home</a> <span>&rsaquo;</span>
    <a href="category.php?id=<?= (int) $product['category_id'] ?>"><?= e($product['category_name']) ?></a>
    <span>&rsaquo;</span> <?= e($product['name']) ?>
</nav>

<section class="panel product">
    <div class="gallery">
        <img id="main-image" src="<?= e($images[0]) ?>" alt="<?= e($product['name']) ?>">
        <?php if (count($images) > 1): ?>
            <div class="thumbs">
                <?php foreach ($images as $i => $src): ?>
                    <button type="button" data-src="<?= e($src) ?>" class="<?= $i === 0 ? 'active' : '' ?>"
                            aria-label="Show image <?= $i + 1 ?>">
                        <img src="<?= e($src) ?>" alt="">
                    </button>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>
    </div>

    <div class="info">
        <h1><?= e($product['name']) ?></h1>
        <p class="muted">Category:
            <a href="category.php?id=<?= (int) $product['category_id'] ?>"><?= e($product['category_name']) ?></a></p>
        <?= stars((int) $product['rating']) ?>

        <p class="price price-lg">
            <strong><?= e(money($salePrice)) ?></strong>
            <?php if ($saving > 0): ?>
                <s><?= e(money($product['price'])) ?></s>
                <span class="badge">Save <?= e(money($saving)) ?></span>
            <?php endif; ?>
        </p>

        <h2>Description</h2>
        <p><?= e($product['description']) ?></p>

        <?php if ($specs): ?>
            <h2>Specifications</h2>
            <table class="specs">
                <tbody>
                <?php foreach ($specs as $spec): ?>
                    <tr><th scope="row"><?= e($spec['name']) ?></th><td><?= e($spec['value']) ?></td></tr>
                <?php endforeach; ?>
                </tbody>
            </table>
        <?php endif; ?>

        <a class="btn" href="category.php?id=<?= (int) $product['category_id'] ?>">&lsaquo; Back to <?= e($product['category_name']) ?></a>
    </div>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
