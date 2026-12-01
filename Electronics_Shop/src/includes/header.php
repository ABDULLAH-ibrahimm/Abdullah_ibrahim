<?php
/**
 * Common header: logo, search bar, language switch, sign in and menu.
 * The menu is built from the Category table.
 * Pages may set $pageTitle, $activeNav and $searchValue before including.
 */
require_once __DIR__ . '/db.php';

$categories = query_all('SELECT category_ID, name, image FROM Category ORDER BY category_ID');

$lang = (($_COOKIE['lang'] ?? 'en') === 'ar') ? 'ar' : 'en';
$dir  = $lang === 'ar' ? 'rtl' : 'ltr';
$activeNav   = $activeNav   ?? '';
$searchValue = $searchValue ?? '';
$title = isset($pageTitle) ? $pageTitle . ' | ' . SITE_NAME : SITE_NAME;
?>
<!DOCTYPE html>
<html lang="<?= $lang ?>" dir="<?= $dir ?>">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title><?= e($title) ?></title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="css/styles.css">
</head>
<body>
<header class="site-header">
    <div class="topbar container">
        <a class="brand" href="index.php">
            <img src="Images/logo.png" alt="" width="42" height="42">
            <span><?= e(SITE_NAME) ?></span>
        </a>

        <form class="search" action="search.php" method="get" role="search">
            <input type="search" name="q" maxlength="100"
                   placeholder="Search products by name..."
                   value="<?= e($searchValue) ?>" aria-label="Search products by name">
            <button type="submit" aria-label="Search">&#128269;</button>
        </form>

        <div class="top-actions">
            <select id="lang" class="lang" aria-label="Language">
                <option value="en" <?= $lang === 'en' ? 'selected' : '' ?>>English</option>
                <option value="ar" <?= $lang === 'ar' ? 'selected' : '' ?>>Arabic</option>
            </select>
            <a class="signin" href="#" title="Sign in is not part of this project">
                <img src="Images/user.png" alt="" width="30" height="30">
                <span>Sign in</span>
            </a>
        </div>
    </div>

    <nav class="menu">
        <ul class="container">
            <li><a href="index.php" class="<?= $activeNav === 'home' ? 'active' : '' ?>">Home</a></li>
            <?php foreach ($categories as $cat): ?>
                <li><a href="category.php?id=<?= (int) $cat['category_ID'] ?>"
                       class="<?= $activeNav === 'cat' . $cat['category_ID'] ? 'active' : '' ?>"><?= e($cat['name']) ?></a></li>
            <?php endforeach; ?>
            <li><a href="discount.php" class="<?= $activeNav === 'discount' ? 'active' : '' ?>">Discounts</a></li>
        </ul>
    </nav>
</header>
<main class="container">
