# L&I Turismos

Site acadêmico de turismo desenvolvido por Lucas Mendes e Izabelly Ferreira durante o curso Técnico em Informática do IFSULDEMINAS — Campus Muzambinho, entre 2022 e 2024. O trabalho apresenta uma agência fictícia e destinos brasileiros, preservando a identidade visual elaborada na disciplina.

## Tecnologias

HTML5 e CSS3, sem frameworks ou etapa de compilação. O mapa da página Sobre é incorporado do Google Maps e depende de conexão com a internet.

## Páginas e funcionalidades

- `index.html`: apresentação do projeto e atalhos para serviços turísticos;
- `pacotes.html`: cartões das cinco regiões brasileiras;
- `sudeste.html`: descrição, carrossel CSS e atalhos externos da região Sudeste;
- `sobre.html`: contexto do projeto e créditos dos autores;
- `contato.html`: formulário exclusivamente visual, sem coleta ou envio de dados.

Os controles de login e registro também são apenas visuais. A revisão removeu referências a uma página inexistente sem criar autenticação.

## Execução

Na raiz do repositório, execute:

```console
python -m http.server 8000
```

Acesse `http://127.0.0.1:8000/tecnologias-web/turismo-brasil/`. Por ser estático, o projeto pode ser hospedado no GitHub Pages, mas o mapa incorporado e os links externos continuam sujeitos à disponibilidade de terceiros.

## Capturas de tela

As capturas devem ser armazenadas em `docs/screenshots/`. O navegador automatizado não estava disponível no ambiente desta revisão, portanto a geração das imagens permanece pendente.

## Créditos

Projeto acadêmico de **Lucas Mendes** e **Izabelly Ferreira**. Fotografias pessoais, biografias detalhadas, link pessoal de rede social e materiais não utilizados foram retirados para reduzir a exposição de dados e recursos sem procedência documentada.
