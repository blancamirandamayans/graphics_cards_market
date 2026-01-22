# Grahics Cards Market Simulation

Simulación en Python de un **mercado de tarjetas gráficas** con stock limitado y agentes con distintas estrategias.

## Diseño 

- `Market`: gestiona el **precio** y **stock** y ejecuta las acciones de los agentes.
- `Agent`: interfaz común con `decide(...)`, implementada en cada tipo de agente para tomar la decisión de qué acción ejecutar. 
- `Simulation`: orquesta iteraciones, ordena los agentes y recopila métricas.

Toda la aleatoriedad depende de un `random.Random` inyectado con una **semilla** (parámetro `--seed`).

## Tipos de agentes implementados

- **RandomAgent**: en cada turno tiene 1/3 de probabilidad de comprar, 1/3 de vender y 1/3 de no hacer nada.
- **TrendAgent**:
  - Si el precio subió >= 1% respecto al final de la iteración anterior: 75% comprar, 25% no hacer nada.
  - Si no: 20% vender, 80% no hacer nada.
- **AntiTrendAgent**:
  - Si el precio bajó <= -1% respecto al final de la iteración anterior: 75% comprar, 25% no hacer nada.
  - Si no: 20% vender, 80% no hacer nada.
- **SmartAgent (1)**: estrategia diseñada para intentar maximizar el beneficio final y finalizar con 0 tarjetas.

## Lógica del SmartAgent

En general el agente comprará cuando haya bajado el precio moderadamenta con respecto a la anterior iteración (-1%) y venderá cuando haya subido moderadamente (+1%). Sin embargo cambiará su comportamiento teniendo en cuenta si la fase de la simulación (primer, segundo y tercer tercio) en la que está y su turno en la iteración actual (primer, segundo y tercer tercio).

Para asegurar que termine con 0 tarjetas en su inventario, cuando las iteraciones que quedan igualan o superan las tarjetas en su inventario, el agente es obligado a vender.

- Si está en la primera fase de la simulación (primer tercio):
  - Si está entre los primeros agentes (en el primer tercio), siempre intentará comprar a no ser que la subida de precio haya sido muy grande (+2%), que entonces esperará. De esta manera estamos intentando "activar" el mercado, ya que los agentes tendenciales seguramente se sumarán a esta tendencia de compra.
  - Si está entre los últimos agentes (en el último tercio), observará la variación del mercado y, con que haya bajado un poco el precio (-0.5%), le bastará para intentar comprar; si ha subido mucho el precio (+2%), entonces intentará vender. En otro caso no hará nada
- Si está en la última fase de la simulación (último tercio):
  - Si está entre los primeros agentes (en el primer tercio), siempre venderá, a no ser que haya bajado mucho el precio (-1.5%), entonces intentará esperar. En este punto es probable que se active la "venta obligatoria" por quedar pocas iteraciones.
  - Si está entre los últimos agentes (en el último tercio), con que el precio haya subido un poco (0.8%) venderá y solo si ha bajado mucho (-1.5%) intentará comprar.

## Ejecución
Desde la carpeta del proyecto:

```bash
python -m graphics_cards_market.cli
```
Los parámetros del comando se pueden modificar, pero tienen los valores de la prueba técnica por defecto:

```bash
"--iters": Número de iteraciones. Por defecto 1.000
"--seed": Semilla de aleatoreidad. Por defecto 42
"--stock": Stock inicial de tarjetas. Por defecto 100.000
"--price": Precio inicial del mercado. Por defecto 200$
"--random_agents": Número de agentes aleatorios. Por defecto 51
"--trend_agents": Número de agentes tendenciales. Por defecto 24
"--anti_trend_agents": Número de agentes anti-tendenciales. Por defecto 24
"--cash": Dinero inicial con el cuentan los agentes. Por defecto 1.000$
"--inventory": Número de tarjetas que tiene cada agente al inicio. Por defecto 0
"--price_variation_after_buy": Variación que experimentará el precio del mercado tras la compra de una tarjeta. Por defecto +0.5%
"--price_variation_after_sell": Variación que experimentará el precio del mercado tras la venta de una tarjeta. Por defecto -0.5%
```

El programa termina imprimiendo datos generales de la simulación:
- Precio final del mercado
- Stock final de tarjetas
- Dinero e inventario del SmartAgent (debería acabar con 0 tarjetas y algo de beneficio)
- Número total de compras ejecutadas
- Número total de ventas ejecutadas

También se ha implementado la opción de imprimir datos de cada iteración pero no se ha incluido en la ejecución del programa ya que no puede hacerse un buen seguimiento en este formato. Para mejoras futuras, prodría escribirse esta información en un CSV para poder analizarla mejor.

## Tests
Debido a falta de tiempo no se han podido incluir todos los test pertinentes.

Se incluyen:
- Test sobre los casos particulares del SmartAgent
- Se simula varias veces para comprobar las constantes del SmartAgent (dinero siempre positivo e inventario con 0 tarjetas)

```bash
python -m unittest discover -v
```

## Posibles mejoras
- Añadir formato CSV o Excel para imprimir la información de cada iteración y poder realizar un posible estudio. Con este se podrían analizar las tendencias y mejorar la lógica del SmartAgent
- Añadir más casos de test.