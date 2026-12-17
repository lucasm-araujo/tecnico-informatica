<h1>Novo produto</h1>
<form action="?page=salvar" method="post">
  <input type="hidden" name="acao" value="cadastrar-produto">
  <label>
    Modelo
    <input type="text" name="modelo" required>
  </label>
  <label>
    Marca
    <input type="text" name="marca" required>
  </label>
  <label>
    Ano
    <input type="number" name="ano" min="1900" max="2100" required>
  </label>
  <button type="submit">Enviar</button>
</form>
