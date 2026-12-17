<?php

declare(strict_types=1);

$configPath = __DIR__ . '/config.local.php';

if (!is_file($configPath)) {
    $mysqli = null;
    $erroConexao = 'Configuração local ausente. Consulte o README do projeto.';
    return;
}

$config = require $configPath;
$chavesObrigatorias = ['host', 'database', 'username', 'password'];

foreach ($chavesObrigatorias as $chave) {
    if (!isset($config[$chave]) || !is_string($config[$chave])) {
        $mysqli = null;
        $erroConexao = 'A configuração local é inválida.';
        return;
    }
}

mysqli_report(MYSQLI_REPORT_OFF);
$mysqli = @new mysqli(
    $config['host'],
    $config['username'],
    $config['password'],
    $config['database'],
);

if ($mysqli->connect_errno) {
    $erroConexao = 'Não foi possível conectar ao banco de dados local.';
    $mysqli = null;
    return;
}

$mysqli->set_charset('utf8mb4');
