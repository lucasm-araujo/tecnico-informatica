<h1>Novo cliente</h1>
<form action="?page=salvar" method="post">
  <input type="hidden" name="acao" value="cadastrar-cliente">
  <label>
    Nome
    <input type="text" name="nome" required>
  </label>
  <label>
    E-mail
    <input type="email" name="email" required>
  </label>
  <label>
    Data de nascimento
    <input type="date" name="data_nascimento" required>
  </label>
  <button type="submit">Enviar</button>
</form>
