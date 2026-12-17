<?php

if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !$mysqli instanceof mysqli) {
    echo '<p>Não foi possível realizar a ação.</p>';
    return;
}

$acao = filter_input(INPUT_POST, 'acao');

if ($acao === 'cadastrar-cliente') {
    $nome = trim((string) filter_input(INPUT_POST, 'nome'));
    $email = trim((string) filter_input(INPUT_POST, 'email'));
    $dataNascimento = (string) filter_input(INPUT_POST, 'data_nascimento');

    if ($nome === '' || !filter_var($email, FILTER_VALIDATE_EMAIL) || $dataNascimento === '') {
        echo '<p>Preencha os dados do cliente corretamente.</p>';
        return;
    }

    $consulta = $mysqli->prepare('INSERT INTO cliente (nome, email, datanasc) VALUES (?, ?, ?)');
    $consulta->bind_param('sss', $nome, $email, $dataNascimento);
    $destino = 'listar-clientes';
} elseif ($acao === 'cadastrar-produto') {
    $modelo = trim((string) filter_input(INPUT_POST, 'modelo'));
    $marca = trim((string) filter_input(INPUT_POST, 'marca'));
    $ano = filter_input(INPUT_POST, 'ano', FILTER_VALIDATE_INT);

    if ($modelo === '' || $marca === '' || $ano === false) {
        echo '<p>Preencha os dados do produto corretamente.</p>';
        return;
    }

    $consulta = $mysqli->prepare('INSERT INTO produto (modelo, marca, ano) VALUES (?, ?, ?)');
    $consulta->bind_param('ssi', $modelo, $marca, $ano);
    $destino = 'listar-produtos';
} else {
    echo '<p>Ação desconhecida.</p>';
    return;
}

if (!$consulta->execute()) {
    echo '<p>Não foi possível salvar o registro.</p>';
    return;
}

header("Location: index.php?page={$destino}");
exit;
