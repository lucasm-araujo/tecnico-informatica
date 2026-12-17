<?php

declare(strict_types=1);

class Carro
{
    public string $marca = 'VW';
    public string $modelo = 'Gol';
    public int $ano = 1998;
    public string $cor = 'Verde';
    public int $quilometragem = 140000;

    public function listarDados(): void
    {
        echo "Marca: {$this->marca}<br>Modelo: {$this->modelo}<br>Ano: {$this->ano}<br>";
        echo "Cor: {$this->cor}<br>KM rodado: {$this->quilometragem}<br><br>";
    }

    public function esconderDados(): void
    {
        echo "Marca: {$this->marca}<br>Modelo: {$this->modelo}<br>Cor: {$this->cor}<br><br>";
    }
}

$carro = new Carro();
$carro->listarDados();
$carro->marca = 'Hyundai';
$carro->modelo = 'HB20';
$carro->ano = 2014;
$carro->cor = 'Branco';
$carro->quilometragem = 42000;
$carro->listarDados();
$carro->esconderDados();
