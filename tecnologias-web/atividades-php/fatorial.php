<?php

declare(strict_types=1);

function calcularFatorial(int $numero): int|string
{
    if ($numero < 0) {
        return 'Não é possível calcular o fatorial de um número negativo.';
    }

    $fatorial = 1;
    for ($i = 2; $i <= $numero; $i++) {
        $fatorial *= $i;
    }

    return $fatorial;
}

$resultado = calcularFatorial(5);
echo 'O fatorial é: ' . $resultado;
