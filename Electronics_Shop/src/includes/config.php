<?php
/**
 * Database connection settings.
 * Values are read from environment variables so the password is never
 * written in the code. Defaults suit a local XAMPP/WAMP installation.
 *
 *   DB_HOST      localhost   (db inside Docker)
 *   DB_PORT      3306
 *   DB_NAME      Ecommerce
 *   DB_USER      root
 *   DB_PASSWORD  (empty)
 */
function env_or(string $name, string $default): string
{
    $value = getenv($name);
    return ($value === false || $value === '') ? $default : $value;
}

define('DB_HOST', env_or('DB_HOST', 'localhost'));
define('DB_PORT', (int) env_or('DB_PORT', '3306'));
define('DB_NAME', env_or('DB_NAME', 'Ecommerce'));
define('DB_USER', env_or('DB_USER', 'root'));
define('DB_PASSWORD', getenv('DB_PASSWORD') === false ? '' : getenv('DB_PASSWORD'));

define('SITE_NAME', 'Electronics Shop');
define('CURRENCY', 'SAR');
