<h1>Lista de produtos</h1>
<?php if (!$mysqli instanceof mysqli): ?>
  <p>Configure o banco local para consultar os produtos.</p>
<?php else: ?>
  <?php $resultado = $mysqli->query('SELECT id, modelo, marca, ano FROM produto ORDER BY id'); ?>
  <?php if ($resultado && $resultado->num_rows > 0): ?>
    <table>
      <thead><tr><th>#</th><th>Modelo</th><th>Marca</th><th>Ano</th></tr></thead>
      <tbody>
        <?php while ($produto = $resultado->fetch_assoc()): ?>
          <tr>
            <td><?= (int) $produto['id'] ?></td>
            <td><?= htmlspecialchars($produto['modelo'], ENT_QUOTES, 'UTF-8') ?></td>
            <td><?= htmlspecialchars($produto['marca'], ENT_QUOTES, 'UTF-8') ?></td>
            <td><?= (int) $produto['ano'] ?></td>
          </tr>
        <?php endwhile; ?>
      </tbody>
    </table>
    <?php $resultado->free(); ?>
  <?php else: ?>
    <p>Nenhum produto encontrado.</p>
  <?php endif; ?>
<?php endif; ?>
