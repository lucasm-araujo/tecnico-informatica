<?php

declare(strict_types=1);

function verificarPrimo(int $numero): bool
{
    if ($numero < 2) {
        return false;
    }

    for ($divisor = 2; $divisor <= sqrt($numero); $divisor++) {
        if ($numero % $divisor === 0) {
            return false;
        }
    }

    return true;
}

echo verificarPrimo(2) ? 'True' : 'False';
