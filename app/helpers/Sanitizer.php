<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Sanitizer {
    public static function html(mixed $value): string {
        return htmlspecialchars((string)$value, ENT_QUOTES | ENT_HTML5, 'UTF-8');
    }
    public static function attr(mixed $value): string {
        return htmlspecialchars((string)$value, ENT_QUOTES | ENT_HTML5, 'UTF-8');
    }
    public static function int(mixed $value): int {
        return (int)filter_var($value, FILTER_SANITIZE_NUMBER_INT);
    }
    public static function email(mixed $value): string|false {
        return filter_var(trim((string)$value), FILTER_SANITIZE_EMAIL);
    }
    public static function strip(mixed $value): string {
        return strip_tags(trim((string)$value));
    }
    public static function truncate(string $str, int $len = 120): string {
        return mb_strlen($str) > $len ? mb_substr($str, 0, $len) . '...' : $str;
    }
}
