<?php

declare(strict_types=1);

require __DIR__ . '/conexao.php';

$pagina = filter_input(INPUT_GET, 'page') ?? 'inicio';

// Processa o POST antes de gerar HTML para permitir o redirecionamento seguro.
if ($pagina === 'salvar') {
    require __DIR__ . '/salvar.php';
}

$paginas = [
    'novo-cliente' => 'novo-cliente.php',
    'listar-clientes' => 'listar-clientes.php',
    'novo-produto' => 'novo-produto.php',
    'listar-produtos' => 'listar-produtos.php',
];
?>
<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cadastro de clientes e produtos</title>
    <link rel="stylesheet" href="estilos.css">
  </head>
  <body>
    <nav class="navegacao" aria-label="Navegação principal">
      <a href="index.php">Início</a>
      <a href="?page=novo-cliente">Novo cliente</a>
      <a href="?page=listar-clientes">Listar clientes</a>
      <a href="?page=novo-produto">Novo produto</a>
      <a href="?page=listar-produtos">Listar produtos</a>
    </nav>
    <main>
      <?php if (isset($erroConexao)): ?>
        <p class="aviso"><?= htmlspecialchars($erroConexao, ENT_QUOTES, 'UTF-8') ?></p>
      <?php endif; ?>

      <?php if (isset($paginas[$pagina])): ?>
        <?php require __DIR__ . '/' . $paginas[$pagina]; ?>
      <?php else: ?>
        <h1>Bem-vindo!</h1>
        <p>Projeto didático de cadastro de clientes e produtos.</p>
      <?php endif; ?>
    </main>
  </body>
</html>
