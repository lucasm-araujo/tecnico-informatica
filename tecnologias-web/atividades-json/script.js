const botaoMostrar = document.querySelector("#mostrar");
const botaoLimpar = document.querySelector("#limpar");
const lista = document.querySelector("#series");
const mensagem = document.querySelector("#mensagem");

let series = [];

// O arquivo precisa ser servido por HTTP para que a requisição seja permitida.
fetch("series.json")
  .then((resposta) => {
    if (!resposta.ok) {
      throw new Error(`Falha ao carregar o JSON: ${resposta.status}`);
    }

    return resposta.json();
  })
  .then((dados) => {
    series = dados;
  })
  .catch(() => {
    mensagem.textContent = "Não foi possível carregar o catálogo.";
  });

botaoMostrar.addEventListener("click", () => {
  lista.replaceChildren();

  for (const serie of series) {
    const item = document.createElement("li");
    item.textContent = `${serie.nome} — ${serie.numeroTemporadas}`;
    lista.appendChild(item);
  }
});

botaoLimpar.addEventListener("click", () => {
  lista.replaceChildren();
  mensagem.textContent = "";
});
