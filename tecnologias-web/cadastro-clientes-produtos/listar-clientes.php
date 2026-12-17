<h1>Lista de clientes</h1>
<?php if (!$mysqli instanceof mysqli): ?>
  <p>Configure o banco local para consultar os clientes.</p>
<?php else: ?>
  <?php $resultado = $mysqli->query('SELECT id, nome, email, datanasc FROM cliente ORDER BY id'); ?>
  <?php if ($resultado && $resultado->num_rows > 0): ?>
    <table>
      <thead><tr><th>#</th><th>Nome</th><th>E-mail</th><th>Data de nascimento</th></tr></thead>
      <tbody>
        <?php while ($cliente = $resultado->fetch_assoc()): ?>
          <tr>
            <td><?= (int) $cliente['id'] ?></td>
            <td><?= htmlspecialchars($cliente['nome'], ENT_QUOTES, 'UTF-8') ?></td>
            <td><?= htmlspecialchars($cliente['email'], ENT_QUOTES, 'UTF-8') ?></td>
            <td><?= htmlspecialchars($cliente['datanasc'], ENT_QUOTES, 'UTF-8') ?></td>
          </tr>
        <?php endwhile; ?>
      </tbody>
    </table>
    <?php $resultado->free(); ?>
  <?php else: ?>
    <p>Nenhum cliente encontrado.</p>
  <?php endif; ?>
<?php endif; ?>
