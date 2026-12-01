# Electronics Shop – MIS423 Web Based Applications

Database-driven electronics shop built with **PHP 8.2 + MySQL 8.0** (Ecommerce database).

## Pages
| Page | URL | What it does |
|------|-----|--------------|
| Home | `index.php` | Welcome banner, category tiles (with product counts), 4 top-rated products |
| Category | `category.php?id=1` | Products of one category |
| Product | `product.php?id=1` | Image gallery, price, saving, rating, description, specifications |
| Search | `search.php?q=samsung` | Search by product name (or "No products found") |
| Discounts | `discount.php?promo=1` | Promotions grouped by date |

## Project structure
```
Electronics_Shop/
├── src/                       web root
│   ├── index.php  category.php  product.php  search.php  discount.php
│   ├── includes/  config.php  db.php  header.php  footer.php  product_card.php
│   ├── css/styles.css
│   └── Images/
├── database/
│   ├── 01_ecommerce_script.sql   creates the database and 7 tables
│   └── 02_script_insert.sql      sample data (15 products)
├── Dockerfile  docker-compose.yml  .env.example
└── README.md
```

## Run with Docker (recommended)
```bash
cp .env.example .env        # set DB_PASSWORD
docker compose up -d --build
```
Open http://localhost:8080 . MySQL runs both SQL scripts automatically the first time.
To reset the database: `docker compose down -v` then `up` again.

## Run with XAMPP / WAMP
1. In MySQL Workbench (or phpMyAdmin) run `database/01_ecommerce_script.sql`, then `database/02_script_insert.sql`.
2. Copy the **contents** of `src/` to `htdocs/ecommerce`.
3. If your MySQL login is not `root` with an empty password, set the environment variables `DB_USER` and `DB_PASSWORD`.
4. Start Apache and MySQL from the XAMPP control panel and open http://localhost/ecommerce/ .

## Configuration (`includes/config.php`)
| Variable | Default | Description |
|----------|---------|-------------|
| `DB_HOST` | `localhost` (`db` in Docker) | MySQL server |
| `DB_PORT` | `3306` | MySQL port |
| `DB_NAME` | `Ecommerce` | Database name |
| `DB_USER` / `DB_PASSWORD` | `root` / (empty) | Login – set in `.env` for Docker |

## Security
- All queries use prepared statements with bound parameters (no SQL injection).
- IDs must be numeric; search text is limited to 100 characters.
- All output is escaped with `htmlspecialchars()` (no XSS).
- Invalid IDs show a friendly 404 page.

## Images
The images in `src/Images/` were recovered from the screenshots in the project report
(product photos, category tiles, promotion cards, logo and user icon). To use higher-quality
originals, replace the files keeping the same names.
