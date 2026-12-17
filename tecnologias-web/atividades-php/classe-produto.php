<?php

declare(strict_types=1);

class Produto
{
    public string $nome = 'Arroz';
    public float $preco = 26.0;
    public string $categoria = 'Alimento';
    public int $codigo = 123456;
    public int $estoque = 250;

    public function listarDados(): void
    {
        echo "Nome: {$this->nome}<br>Preço: {$this->preco}<br>Categoria: {$this->categoria}<br>";
        echo "Código: {$this->codigo}<br>Estoque: {$this->estoque}<br><br>";
    }

    public function esconderDados(): void
    {
        echo "Nome: {$this->nome}<br>Preço: {$this->preco}<br>Categoria: {$this->categoria}<br><br>";
    }
}

$produto = new Produto();
$produto->listarDados();
$produto->nome = 'Feijão';
$produto->preco = 17.0;
$produto->categoria = 'Alimento';
$produto->codigo = 654321;
$produto->estoque = 145;
$produto->listarDados();
$produto->esconderDados();
