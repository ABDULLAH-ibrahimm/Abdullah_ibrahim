<?php
/**
 * Product information page: product.php?id=...
 * Name, image gallery, price, saving, rating, description and
 * specifications (when the product has any).
 */
require_once __DIR__ . '/includes/db.php';

$id = get_id();
$product = $id === null ? null : query_one(
    'SELECT p.*, c.name AS category_name
       FROM Product p
       JOIN Category c ON c.category_ID = p.category_ID
      WHERE p.product_ID = ?',
    'i',
    [$id]
);

if ($product === null) {
    not_found('Product not found', 'The product you are looking for does not exist.');
}

$gallery = query_all('SELECT name FROM image WHERE product_id = ? ORDER BY image_ID', 'i', [$product['product_ID']]);

$specs = query_all(
    'SELECT s.name, ps.specification_value
       FROM Product_Specification ps
       JOIN Specification s ON s.specification_ID = ps.specification_ID
      WHERE ps.product_ID = ?
      ORDER BY s.specification_ID',
    'i',
    [$product['product_ID']]
);

$images    = array_merge([$product['image']], array_column($gallery, 'name'));
$salePrice = $product['sold'] !== null ? (float) $product['sold'] : (float) $product['price'];
$saving    = (float) $product['price'] - $salePrice;

$pageTitle = $product['name'];
$activeNav = 'cat' . $product['category_ID'];
require __DIR__ . '/includes/header.php';
?>
<nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="index.php">Home</a> <span>&rsaquo;</span>
    <a href="category.php?id=<?= (int) $product['category_ID'] ?>"><?= e($product['category_name']) ?></a>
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
            <a href="category.php?id=<?= (int) $product['category_ID'] ?>"><?= e($product['category_name']) ?></a></p>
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
                    <tr><th scope="row"><?= e($spec['name']) ?></th><td><?= e($spec['specification_value']) ?></td></tr>
                <?php endforeach; ?>
                </tbody>
            </table>
        <?php endif; ?>

        <a class="btn" href="category.php?id=<?= (int) $product['category_ID'] ?>">&lsaquo; Back to <?= e($product['category_name']) ?></a>
    </div>
</section>
<?php require __DIR__ . '/includes/footer.php'; ?>
