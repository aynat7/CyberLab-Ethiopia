<?php
if (!defined('CYBERLAB')) { die('Direct access not permitted'); }

class Validator {
    private array $errors = [];

    public function required(string $field, mixed $value, string $label = ''): self {
        if (trim((string)$value) === '') { $this->errors[$field] = ($label ?: $field) . ' is required.'; }
        return $this;
    }
    public function minLength(string $field, mixed $value, int $min, string $label = ''): self {
        if (strlen((string)$value) < $min) { $this->errors[$field] = ($label ?: $field) . " must be at least {$min} characters."; }
        return $this;
    }
    public function maxLength(string $field, mixed $value, int $max, string $label = ''): self {
        if (strlen((string)$value) > $max) { $this->errors[$field] = ($label ?: $field) . " must not exceed {$max} characters."; }
        return $this;
    }
    public function email(string $field, mixed $value): self {
        if (!filter_var(trim((string)$value), FILTER_VALIDATE_EMAIL)) { $this->errors[$field] = 'Please enter a valid email address.'; }
        return $this;
    }
    public function matches(string $field, mixed $value, mixed $compare, string $label = ''): self {
        if ($value !== $compare) { $this->errors[$field] = ($label ?: $field) . ' does not match.'; }
        return $this;
    }
    public function inArray(string $field, mixed $value, array $allowed, string $label = ''): self {
        if (!in_array($value, $allowed, true)) { $this->errors[$field] = ($label ?: $field) . ' contains an invalid value.'; }
        return $this;
    }
    public function hasErrors(): bool { return !empty($this->errors); }
    public function getErrors(): array { return $this->errors; }
    public function getFirstError(): string { return reset($this->errors) ?: ''; }
}
