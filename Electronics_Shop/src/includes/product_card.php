<?php
/**
 * Reusable product card.
 * Expects $product with: product_ID, name, description, price, sold, rating, image.
 */
$salePrice = $product['sold'] !== null ? $product['sold'] : $product['price'];
$onSale    = $product['sold'] !== null && (float) $product['sold'] < (float) $product['price'];
?>
<article class="card">
    <a class="card-img" href="product.php?id=<?= (int) $product['product_ID'] ?>">
        <img src="<?= e($product['image']) ?>" alt="<?= e($product['name']) ?>" loading="lazy">
    </a>
    <div class="card-body">
        <h3><a href="product.php?id=<?= (int) $product['product_ID'] ?>"><?= e($product['name']) ?></a></h3>
        <p class="desc"><?= e($product['description']) ?></p>
        <?= stars((int) $product['rating']) ?>
        <p class="price">
            <strong><?= e(money($salePrice)) ?></strong>
            <?php if ($onSale): ?><s><?= e(money($product['price'])) ?></s><?php endif; ?>
        </p>
        <a class="btn btn-block" href="product.php?id=<?= (int) $product['product_ID'] ?>">View details</a>
    </div>
</article>
