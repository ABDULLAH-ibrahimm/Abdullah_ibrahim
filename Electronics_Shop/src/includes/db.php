<?php
/**
 * Database connection, query and formatting helpers.
 * Every query uses a prepared statement with bound parameters,
 * which protects the site against SQL injection.
 */
require_once __DIR__ . '/config.php';

mysqli_report(MYSQLI_REPORT_ERROR | MYSQLI_REPORT_STRICT);

/** Returns one shared mysqli connection. */
function db(): mysqli
{
    static $conn = null;
    if ($conn === null) {
        try {
            $conn = new mysqli(DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, DB_PORT);
            $conn->set_charset('utf8mb4');
        } catch (mysqli_sql_exception $e) {
            http_response_code(500);
            exit('<h1>Database connection failed</h1><p>Check the settings in includes/config.php or your .env file.</p>');
        }
    }
    return $conn;
}

/**
 * Runs a prepared statement and returns all rows as associative arrays.
 * $types follows mysqli bind_param: i = integer, s = string, d = double.
 */
function db_query(string $sql, string $types = '', array $params = []): array
{
    $stmt = db()->prepare($sql);
    if ($types !== '') {
        $stmt->bind_param($types, ...$params);
    }
    $stmt->execute();
    $result = $stmt->get_result();
    $rows = $result ? $result->fetch_all(MYSQLI_ASSOC) : [];
    $stmt->close();
    return $rows;
}

/** Returns the first row or null. */
function db_query_one(string $sql, string $types = '', array $params = []): ?array
{
    $rows = db_query($sql, $types, $params);
    return $rows[0] ?? null;
}

/* ---------------------------------------------------------------- *
 *  Helpers
 * ---------------------------------------------------------------- */

/** Escape output (prevents cross-site scripting). */
function e($value): string
{
    return htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

/** Reads a positive integer id from the query string, or null. */
function get_id(string $key = 'id'): ?int
{
    $raw = $_GET[$key] ?? '';
    if (!is_string($raw) || !ctype_digit($raw)) {
        return null;
    }
    $id = (int) $raw;
    return $id > 0 ? $id : null;
}

/** 1499.00 -> "1,499 SAR" */
function money($amount): string
{
    $amount = (float) $amount;
    $decimals = floor($amount) == $amount ? 0 : 2;
    return number_format($amount, $decimals) . ' ' . CURRENCY;
}

/** Rating out of 5 as stars. */
function stars(int $rating): string
{
    $rating = max(0, min(5, $rating));
    return '<span class="stars" title="' . $rating . ' out of 5" aria-label="Rated ' . $rating . ' out of 5">'
        . str_repeat('★', $rating)
        . '<span class="stars-off">' . str_repeat('★', 5 - $rating) . '</span></span>';
}

/** Shows a friendly 404 page and stops. */
function not_found(string $title, string $message): void
{
    http_response_code(404);
    $pageTitle = $title;
    require __DIR__ . '/header.php';
    echo '<section class="panel notfound">'
        . '<h1>' . e($title) . '</h1>'
        . '<p>' . e($message) . '</p>'
        . '<a class="btn" href="index.php">Back to home</a>'
        . '</section>';
    require __DIR__ . '/footer.php';
    exit;
}
