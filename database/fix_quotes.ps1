$filePath = "C:\xampp\htdocs\CyberLab-Ethiopia\database\seed_modules.php"
$bytes = [System.IO.File]::ReadAllBytes($filePath)
$str = [System.Text.Encoding]::UTF8.GetString($bytes)
$bad = [char]39 + [char]34 + [char]39 + [char]34 + [char]39
$good = [char]92 + [char]39
$fixed = $str.Replace($bad, $good)
[System.IO.File]::WriteAllText($filePath, $fixed, [System.Text.Encoding]::UTF8)
