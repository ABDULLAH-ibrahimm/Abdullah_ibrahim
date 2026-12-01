<?php
/**
 * Home page: welcome banner, category tiles (with product counts)
 * and the 4 best-rated products.
 */
require_once __DIR__ . '/includes/db.php';

$pageTitle = 'Home';
$activeNav = 'home';

$tiles = db_query(
    'SELECT c.id, c.name, c.image, COUNT(p.id) AS total
       FROM Category c
       LEFT JOIN Product p ON p.category_id = c.id
      GROUP BY c.id, c.name, c.image
      ORDER BY c.id'
);

$topProducts = db_query(
    'SELECT id, name, description, price, sold, rating, image
       FROM Product
      ORDER BY rating DESC, id ASC
      LIMIT 4'
);

require __DIR__ . '/includes/header.php';
?>
<section class="hero">
    <div class="hero-text">
        <h1>Welcome to the Electronics Shop</h1>
        <p>Browse computers, mobiles and games. Pick a category or search for a product by name.</p>
        <a class="btn btn-accent" href="discount.php">See this week's discounts</a>
    </div>
</section>

<h2 class="section-title">Shop by category</h2>
<div class="grid">
    <?php foreach ($tiles as $tile): ?>
        <a class="tile" href="category.php?id=<?= (int) $tile['id'] ?>">
            <img src="<?= e($tile['image']) ?>" alt="<?= e($tile['name']) ?>">
            <h3><?= e($tile['name']) ?></h3>
            <span><?= (int) $tile['total'] ?> products</span>
        </a>
    <?php endforeach; ?>
</div>

<h2 class="section-title">Top rated products</h2>
<div class="grid">
    <?php foreach ($topProducts as $product) { include __DIR__ . '/includes/product_card.php'; } ?>
</div>
<?php require __DIR__ . '/includes/footer.php'; ?>
