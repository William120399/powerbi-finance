# Medidas

Todas las medidas DAX visibles del modelo, por carpeta. Generado a partir de la definición del modelo.

## Estado de resultados

### Ingresos

Ventas del período. Importe real.

```dax
Ingresos =
CALCULATE([Importe real], Cuenta[Rubro] = "Ingresos")
```

### Costo de ventas

Costo directo real de los bienes y servicios vendidos.

```dax
Costo de ventas =
CALCULATE([Importe real], Cuenta[Rubro] = "Costo de ventas")
```

### Utilidad bruta

Ingresos menos costo de ventas. Importe real.

```dax
Utilidad bruta =
[Ingresos] - [Costo de ventas]
```

### Margen bruto

Utilidad bruta como parte de los ingresos. Valor real.

```dax
Margen bruto =
DIVIDE([Utilidad bruta], [Ingresos])
```

### Gastos operativos

Nómina, fletes, software, alquiler y otros gastos corrientes. Importe real.

```dax
Gastos operativos =
CALCULATE([Importe real], Cuenta[Rubro] = "Gastos operativos")
```

### EBITDA

Utilidad antes de intereses, impuestos y depreciación. Importe real.

```dax
EBITDA =
[Utilidad bruta] - [Gastos operativos]
```

### Margen EBITDA

EBITDA real como parte de los ingresos.

```dax
Margen EBITDA =
DIVIDE([EBITDA], [Ingresos])
```

### Utilidad neta

Utilidad después de depreciación, intereses e impuestos. Importe real.

```dax
Utilidad neta =
[EBITDA]
    - CALCULATE([Importe real], Cuenta[Rubro] = "Depreciación")
    - CALCULATE([Importe real], Cuenta[Rubro] = "Intereses")
    - CALCULATE([Importe real], Cuenta[Rubro] = "Impuesto a la renta")
```

### Ingresos presupuesto

Ventas del período. Importe presupuestado.

```dax
Ingresos presupuesto =
CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Ingresos")
```

### Costo de ventas presupuesto

Costo directo presupuestado de los bienes y servicios vendidos.

```dax
Costo de ventas presupuesto =
CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Costo de ventas")
```

### Utilidad bruta presupuesto

Ingresos menos costo de ventas. Importe presupuestado.

```dax
Utilidad bruta presupuesto =
[Ingresos presupuesto] - [Costo de ventas presupuesto]
```

### Margen bruto presupuesto

Utilidad bruta como parte de los ingresos. Valor presupuestado.

```dax
Margen bruto presupuesto =
DIVIDE([Utilidad bruta presupuesto], [Ingresos presupuesto])
```

### Gastos operativos presupuesto

Nómina, fletes, software, alquiler y otros gastos corrientes. Importe presupuestado.

```dax
Gastos operativos presupuesto =
CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Gastos operativos")
```

### EBITDA presupuesto

Utilidad antes de intereses, impuestos y depreciación. Importe presupuestado.

```dax
EBITDA presupuesto =
[Utilidad bruta presupuesto] - [Gastos operativos presupuesto]
```

### Margen EBITDA presupuesto

EBITDA presupuestado como parte de los ingresos.

```dax
Margen EBITDA presupuesto =
DIVIDE([EBITDA presupuesto], [Ingresos presupuesto])
```

### Utilidad neta presupuesto

Utilidad después de depreciación, intereses e impuestos. Importe presupuestado.

```dax
Utilidad neta presupuesto =
[EBITDA presupuesto]
    - CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Depreciación")
    - CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Intereses")
    - CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Impuesto a la renta")
```

## Comparaciones

### Ingresos vs presupuesto

Ingresos por encima (+) o por debajo (-) del presupuesto.

```dax
Ingresos vs presupuesto =
[Ingresos] - [Ingresos presupuesto]
```

### Ingresos vs presupuesto %

Ingresos: variación como parte del presupuesto.

```dax
Ingresos vs presupuesto % =
DIVIDE([Ingresos vs presupuesto], ABS([Ingresos presupuesto]))
```

### EBITDA vs presupuesto

EBITDA por encima (+) o por debajo (-) del presupuesto.

```dax
EBITDA vs presupuesto =
[EBITDA] - [EBITDA presupuesto]
```

### EBITDA vs presupuesto %

EBITDA: variación como parte del presupuesto.

```dax
EBITDA vs presupuesto % =
DIVIDE([EBITDA vs presupuesto], ABS([EBITDA presupuesto]))
```

### Utilidad neta vs presupuesto

Utilidad neta por encima (+) o por debajo (-) del presupuesto.

```dax
Utilidad neta vs presupuesto =
[Utilidad neta] - [Utilidad neta presupuesto]
```

### Utilidad neta vs presupuesto %

Utilidad neta: variación como parte del presupuesto.

```dax
Utilidad neta vs presupuesto % =
DIVIDE([Utilidad neta vs presupuesto], ABS([Utilidad neta presupuesto]))
```

### Gastos operativos vs presupuesto

Gasto por debajo (+) o por encima (-) del presupuesto.

```dax
Gastos operativos vs presupuesto =
[Gastos operativos presupuesto] - [Gastos operativos]
```

### Gastos operativos vs presupuesto %

Gastos operativos: variación como parte del presupuesto.

```dax
Gastos operativos vs presupuesto % =
DIVIDE([Gastos operativos vs presupuesto], ABS([Gastos operativos presupuesto]))
```

### Margen bruto vs presupuesto

Margen bruto menos presupuesto, en puntos porcentuales.

```dax
Margen bruto vs presupuesto =
([Margen bruto] - [Margen bruto presupuesto]) * 100
```

### Ingresos año anterior

Ingresos en el mismo período del año anterior.

```dax
Ingresos año anterior =
CALCULATE([Ingresos], SAMEPERIODLASTYEAR(Calendario[Fecha]))
```

### Ingresos vs año anterior %

Ingresos: crecimiento frente al mismo período del año anterior.

```dax
Ingresos vs año anterior % =
DIVIDE([Ingresos] - [Ingresos año anterior], ABS([Ingresos año anterior]))
```

### EBITDA año anterior

EBITDA en el mismo período del año anterior.

```dax
EBITDA año anterior =
CALCULATE([EBITDA], SAMEPERIODLASTYEAR(Calendario[Fecha]))
```

### EBITDA vs año anterior %

EBITDA: crecimiento frente al mismo período del año anterior.

```dax
EBITDA vs año anterior % =
DIVIDE([EBITDA] - [EBITDA año anterior], ABS([EBITDA año anterior]))
```

## Página de resultados

### Línea real

Valor real de la línea del estado de resultados en la fila actual.

```dax
Línea real =
VAR NumLinea = SELECTEDVALUE('Estado de resultados'[Orden])
RETURN
    SWITCH(
        NumLinea,
        1, [Ingresos],
        2, [Costo de ventas],
        3, [Utilidad bruta],
        4, [Margen bruto],
        12, [Gastos operativos],
        13, [EBITDA],
        14, [Margen EBITDA],
        15, CALCULATE([Importe real], Cuenta[Rubro] = "Depreciación"),
        16, CALCULATE([Importe real], Cuenta[Rubro] = "Intereses"),
        17, CALCULATE([Importe real], Cuenta[Rubro] = "Impuesto a la renta"),
        18, [Utilidad neta],
        CALCULATE([Importe real], TREATAS(VALUES('Estado de resultados'[Código de cuenta]), Cuenta[Código de cuenta]))
    )
```

### Línea presupuesto

Valor presupuestado de la línea en la fila actual.

```dax
Línea presupuesto =
VAR NumLinea = SELECTEDVALUE('Estado de resultados'[Orden])
RETURN
    SWITCH(
        NumLinea,
        1, [Ingresos presupuesto],
        2, [Costo de ventas presupuesto],
        3, [Utilidad bruta presupuesto],
        4, [Margen bruto presupuesto],
        12, [Gastos operativos presupuesto],
        13, [EBITDA presupuesto],
        14, [Margen EBITDA presupuesto],
        15, CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Depreciación"),
        16, CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Intereses"),
        17, CALCULATE([Importe presupuestado], Cuenta[Rubro] = "Impuesto a la renta"),
        18, [Utilidad neta presupuesto],
        CALCULATE([Importe presupuestado], TREATAS(VALUES('Estado de resultados'[Código de cuenta]), Cuenta[Código de cuenta]))
    )
```

### Línea año anterior

Valor de la línea un año antes.

```dax
Línea año anterior =
CALCULATE([Línea real], SAMEPERIODLASTYEAR(Calendario[Fecha]))
```

### Línea variación

Diferencia con el presupuesto. Positivo siempre es bueno para la utilidad, tanto en ingresos como en costos.

```dax
Línea variación =
VAR Brecha = [Línea real] - [Línea presupuesto]
VAR Unidad = IF(SELECTEDVALUE('Estado de resultados'[Tipo]) = "porcentaje", 100, 1)
RETURN
    Brecha * Unidad * SELECTEDVALUE('Estado de resultados'[Signo])
```

### Línea variación %

Diferencia con el presupuesto, como parte del presupuesto.

```dax
Línea variación % =
IF(
    SELECTEDVALUE('Estado de resultados'[Tipo]) = "importe",
    DIVIDE([Línea variación], ABS([Línea presupuesto]))
)
```

## Puente de EBITDA

### Valor del puente

Reparte el cambio entre el EBITDA presupuestado y el real en volumen de ventas, margen bruto y gastos. Las partes suman exactamente la diferencia.

```dax
Valor del puente =
VAR EsReal = SELECTEDVALUE('Escenario del puente'[Escenario]) = "Real"
VAR EfectoVolumen = ([Ingresos] - [Ingresos presupuesto]) * [Margen bruto presupuesto]
VAR EfectoMargen = ([Margen bruto] - [Margen bruto presupuesto]) * [Ingresos]
VAR GastoTecnologia = IF(EsReal, CALCULATE([Gastos operativos], 'Área'[Área] = "Tecnología"), CALCULATE([Gastos operativos presupuesto], 'Área'[Área] = "Tecnología"))
VAR GastoLogistica = IF(EsReal, CALCULATE([Gastos operativos], 'Área'[Área] = "Logística"), CALCULATE([Gastos operativos presupuesto], 'Área'[Área] = "Logística"))
VAR GastoTotal = IF(EsReal, [Gastos operativos], [Gastos operativos presupuesto])
RETURN
    SUMX(
        VALUES('Causa del puente'[Causa]),
        SWITCH(
            'Causa del puente'[Causa],
            "Volumen", [Utilidad bruta presupuesto] + IF(EsReal, EfectoVolumen),
            "Margen", IF(EsReal, EfectoMargen, 0),
            "Tecnología", -GastoTecnologia,
            "Logística", -GastoLogistica,
            "Otros", -(GastoTotal - GastoTecnologia - GastoLogistica)
        )
    )
```

## Caja

### Saldo de caja

Dinero en el banco al final del período. Vacío en los meses que aún no cierran.

```dax
Saldo de caja =
VAR UltimoDia = MAX(Calendario[Fecha])
VAR PrimerDia = MIN(Calendario[Fecha])
VAR UltimoReal = CALCULATE(MAX('Movimientos de caja'[Mes]), REMOVEFILTERS(Calendario))
RETURN
    IF(
        PrimerDia <= UltimoReal,
        CALCULATE(SUM('Movimientos de caja'[Importe]), REMOVEFILTERS(Calendario), Calendario[Fecha] <= UltimoDia)
    )
```

### Movimiento neto de caja

Dinero que entra menos dinero que sale.

```dax
Movimiento neto de caja =
CALCULATE(SUM('Movimientos de caja'[Importe]), 'Movimientos de caja'[Flujo de caja] <> "Saldo inicial")
```

### Caja según escenario

Caja final proyectada después de los controles. Vender menos también reduce lo que deben los clientes, el inventario y las cuentas de proveedores, así que la caja puede aguantar al principio y caer después.

```dax
Caja según escenario =
VAR EsteMes = MAX('Pronóstico de caja'[Mes])
VAR AlzaVentas = [Cambio en ventas elegido] / 100
VAR AlzaMargen = [Cambio en margen elegido] / 100
VAR DiasExtra = [Cambio en días de cobro elegido]
VAR TasaImpuesto = 0.27
VAR TodosLosMeses = CALCULATETABLE('Pronóstico de caja', REMOVEFILTERS(Calendario), REMOVEFILTERS('Pronóstico de caja'))
VAR HastaElMes = FILTER(TodosLosMeses, 'Pronóstico de caja'[Mes] <= EsteMes)
VAR UltimosDos = FILTER(HastaElMes, 'Pronóstico de caja'[Mes] >= EDATE(EsteMes, -1))
VAR Base = FILTER(HastaElMes, 'Pronóstico de caja'[Mes] = EsteMes)
// Utilidad que se gana o se pierde cada mes, después de impuestos. El impuesto nunca baja de cero
VAR UtilidadExtra =
    SUMX(
        HastaElMes,
        VAR Ganancia = AlzaVentas * ('Pronóstico de caja'[Ingresos] - 'Pronóstico de caja'[Costo de ventas]) + AlzaMargen * (1 + AlzaVentas) * 'Pronóstico de caja'[Ingresos]
        RETURN Ganancia - MAX('Pronóstico de caja'[Impuestos] + TasaImpuesto * Ganancia, 0) + 'Pronóstico de caja'[Impuestos]
    )
// Clientes: lo que deben sigue a las ventas de los dos últimos meses
VAR VentasPronostico = SUMX(UltimosDos, 'Pronóstico de caja'[Ingresos])
VAR VentasReales = CALCULATE([Ingresos], REMOVEFILTERS(Calendario), 'Libro mayor'[Mes] = EDATE(EsteMes, -1))
VAR VentasEscenario = VentasPronostico * (1 + AlzaVentas) + VentasReales
VAR PorCobrarBase = SUMX(Base, 'Pronóstico de caja'[Cuentas por cobrar])
VAR PorCobrarExtra = PorCobrarBase * (DIVIDE(VentasEscenario, VentasPronostico + VentasReales) - 1) + DiasExtra / 61 * VentasEscenario
// El inventario se mueve con las ventas
VAR InventarioExtra = AlzaVentas * SUMX(Base, 'Pronóstico de caja'[Inventario])
// Proveedores: lo que se les debe sigue a las compras de los dos últimos meses
VAR UltimosMeses = TOPN(2, TodosLosMeses, 'Pronóstico de caja'[Mes], DESC)
VAR ParteProveedores = DIVIDE(MAXX(TOPN(1, UltimosMeses, 'Pronóstico de caja'[Mes], DESC), 'Pronóstico de caja'[Cuentas por pagar]), SUMX(UltimosMeses, 'Pronóstico de caja'[Compras]))
VAR PrimerMes = MINX(TodosLosMeses, 'Pronóstico de caja'[Mes])
VAR InventarioInicial = CALCULATE(SUM(Saldos[Inventario]), REMOVEFILTERS(Calendario), Saldos[Mes] = EDATE(PrimerMes, -1))
VAR ComprasExtra = AlzaVentas * (SUMX(UltimosDos, 'Pronóstico de caja'[Compras]) + IF(EDATE(EsteMes, -1) <= PrimerMes, InventarioInicial))
VAR PorPagarExtra = ParteProveedores * ComprasExtra
RETURN
    IF(NOT ISBLANK(EsteMes), SUMX(Base, 'Pronóstico de caja'[Caja final]) + UtilidadExtra - PorCobrarExtra - InventarioExtra + PorPagarExtra)
```

### Línea de pronóstico de caja

Escenario de caja que parte del último saldo real, para que las dos líneas se unan en el gráfico.

```dax
Línea de pronóstico de caja =
VAR UltimoReal = CALCULATE(MAX('Movimientos de caja'[Mes]), REMOVEFILTERS(Calendario))
RETURN
    IF(MIN(Calendario[Fecha]) = UltimoReal, [Saldo de caja], [Caja según escenario])
```

### Línea inferior de caja

Límite inferior del rango de 80% alrededor del escenario de caja.

```dax
Línea inferior de caja =
VAR UltimoReal = CALCULATE(MAX('Movimientos de caja'[Mes]), REMOVEFILTERS(Calendario))
RETURN
    IF(
        MIN(Calendario[Fecha]) = UltimoReal,
        [Saldo de caja],
        [Caja según escenario] + SUM('Pronóstico de caja'[Caja límite inferior]) - SUM('Pronóstico de caja'[Caja final])
    )
```

### Línea superior de caja

Límite superior del rango de 80% alrededor del escenario de caja.

```dax
Línea superior de caja =
VAR UltimoReal = CALCULATE(MAX('Movimientos de caja'[Mes]), REMOVEFILTERS(Calendario))
RETURN
    IF(
        MIN(Calendario[Fecha]) = UltimoReal,
        [Saldo de caja],
        [Caja según escenario] + SUM('Pronóstico de caja'[Caja límite superior]) - SUM('Pronóstico de caja'[Caja final])
    )
```

### Línea de caja mínima

El control de caja mínima, dibujado como línea.

```dax
Línea de caja mínima =
IF(NOT ISBLANK([Saldo de caja]) || NOT ISBLANK([Caja según escenario]), [Caja mínima elegida])
```

### Punto más bajo de caja

Saldo de fin de mes más bajo proyectado en los próximos 12 meses.

```dax
Punto más bajo de caja =
MINX(VALUES('Pronóstico de caja'[Mes]), [Caja según escenario])
```

### Punto más bajo, caso prudente

Saldo de fin de mes más bajo si la caja sigue el borde inferior de la banda sombreada.

```dax
Punto más bajo, caso prudente =
MINX(
    VALUES('Pronóstico de caja'[Mes]),
    [Caja según escenario] + CALCULATE(SUM('Pronóstico de caja'[Caja límite inferior]) - SUM('Pronóstico de caja'[Caja final]))
)
```

### Mes del punto más bajo

Mes en que la caja proyectada es más baja.

```dax
Mes del punto más bajo =
VAR Peor = TOPN(1, VALUES('Pronóstico de caja'[Mes]), [Caja según escenario], ASC)
RETURN
    FORMAT(MAXX(Peor, 'Pronóstico de caja'[Mes]), "mmmm", "es-ES") & " de " & YEAR(MAXX(Peor, 'Pronóstico de caja'[Mes]))
```

### Meses bajo el mínimo

Meses pronosticados que cierran por debajo de la caja mínima.

```dax
Meses bajo el mínimo =
COUNTROWS(FILTER(VALUES('Pronóstico de caja'[Mes]), [Caja según escenario] < [Caja mínima elegida])) + 0
```

### Caja en 12 meses

Caja proyectada al final del pronóstico.

```dax
Caja en 12 meses =
VAR UltimoMes = MAX('Pronóstico de caja'[Mes])
RETURN
    CALCULATE([Caja según escenario], 'Pronóstico de caja'[Mes] = UltimoMes)
```

## Cobranza

### Por cobrar

Facturas sin pagar en la fecha de cierre.

```dax
Por cobrar =
SUM('Facturas pendientes'[Importe pendiente])
```

### Vencido

Facturas sin pagar que ya vencieron.

```dax
Vencido =
CALCULATE([Por cobrar], 'Facturas pendientes'[Días de atraso] > 0)
```

### Vencido %

Parte de lo que está por cobrar que ya venció.

```dax
Vencido % =
DIVIDE([Vencido], [Por cobrar])
```

### Puesto por monto vencido

Puesto del cliente según su monto vencido.

```dax
Puesto por monto vencido =
RANKX(ALL(Cliente), [Vencido])
```

### Factura más antigua

Días de atraso de la factura sin pagar más antigua.

```dax
Factura más antigua =
MAX('Facturas pendientes'[Días de atraso])
```

### Días de cobro

Días promedio que tardan en pagar los clientes, según el saldo y las ventas de los dos últimos meses. Un mes a la vez.

```dax
Días de cobro =
VAR UltimoDia = MAX(Calendario[Fecha])
VAR Adeudado = SUM(Saldos[Cuentas por cobrar])
VAR DosMeses = CALCULATE([Ingresos], DATESINPERIOD(Calendario[Fecha], UltimoDia, -2, MONTH))
RETURN
    IF(NOT ISBLANK(Adeudado) && COUNTROWS(VALUES(Saldos[Mes])) = 1, DIVIDE(Adeudado, DosMeses) * 61)
```

### Días de cobro actuales

Días de cobro en el último mes cerrado.

```dax
Días de cobro actuales =
CALCULATE([Días de cobro], Calendario[Meses desde el cierre] = 0)
```

### Días de cobro hace un año

Días de cobro 12 meses antes del último cierre.

```dax
Días de cobro hace un año =
CALCULATE([Días de cobro], Calendario[Meses desde el cierre] = -12)
```

## Precisión del pronóstico

### Valor real

Lo que pasó de verdad.

```dax
Valor real =
SUM('Prueba del pronóstico'[Real])
```

### Pronóstico del modelo

Lo que dijo el modelo, solo con los datos disponibles en ese momento.

```dax
Pronóstico del modelo =
SUM('Prueba del pronóstico'[Modelo])
```

### Error promedio, modelo

Distancia promedio entre el modelo y la realidad.

```dax
Error promedio, modelo =
AVERAGEX('Prueba del pronóstico', ABS('Prueba del pronóstico'[Modelo] - 'Prueba del pronóstico'[Real]))
```

### Error promedio, regla simple

La misma prueba para una regla simple: año pasado más crecimiento en ingresos, sin cambios en caja.

```dax
Error promedio, regla simple =
AVERAGEX('Prueba del pronóstico', ABS('Prueba del pronóstico'[Regla simple] - 'Prueba del pronóstico'[Real]))
```

### Error en ingresos, modelo

Error promedio en ingresos, como parte de los ingresos reales.

```dax
Error en ingresos, modelo =
CALCULATE(DIVIDE(SUMX('Prueba del pronóstico', ABS('Prueba del pronóstico'[Modelo] - 'Prueba del pronóstico'[Real])), SUM('Prueba del pronóstico'[Real])), 'Prueba del pronóstico'[Concepto] = "Ingresos")
```

### Error en ingresos, regla simple

El mismo error para la regla simple.

```dax
Error en ingresos, regla simple =
CALCULATE(DIVIDE(SUMX('Prueba del pronóstico', ABS('Prueba del pronóstico'[Regla simple] - 'Prueba del pronóstico'[Real])), SUM('Prueba del pronóstico'[Real])), 'Prueba del pronóstico'[Concepto] = "Ingresos")
```

### Pronósticos probados

Número de fechas pasadas en las que se volvió a ejecutar el modelo.

```dax
Pronósticos probados =
DISTINCTCOUNT('Prueba del pronóstico'[Fecha del pronóstico])
```

## Textos y colores

### Titular de Resumen

Titular de la página Resumen. Se reescribe con el mes y la vista elegidos.

```dax
Titular de Resumen =
"Ventas " & FORMAT([Ingresos vs presupuesto %], "+0.0%;-0.0%;0.0%") & ", EBITDA " & FORMAT([EBITDA vs presupuesto %], "+0.0%;-0.0%;0.0%") & " y margen bruto " & FORMAT([Margen bruto vs presupuesto], "+0.0;-0.0;0.0") & " puntos frente al presupuesto"
```

### Titular de Resultados

Titular de la página Resultados.

```dax
Titular de Resultados =
VAR Utilidad = [Utilidad neta]
VAR Brecha = [Utilidad neta vs presupuesto]
RETURN
    "La utilidad neta es " & FORMAT(Utilidad, IF(ABS(Utilidad) >= 1000000, "$0.00,,M", "$#,##0,K")) & ", " & FORMAT(ABS(Brecha), "$#,##0,K") & IF(Brecha < 0, " por debajo", " por encima") & " del presupuesto"
```

### Titular de Gastos

Titular de la página Gastos.

```dax
Titular de Gastos =
VAR Brecha = [Gastos operativos vs presupuesto]
VAR Peor = TOPN(1, FILTER(VALUES('Área'[Área]), NOT ISBLANK([Gastos operativos presupuesto])), [Gastos operativos vs presupuesto], ASC)
VAR NombrePeor = MAXX(Peor, 'Área'[Área])
VAR BrechaPeor = MAXX(Peor, [Gastos operativos vs presupuesto])
RETURN
    "Gastos " & FORMAT(ABS(Brecha), "$#,##0,K") & IF(Brecha < 0, " sobre", " bajo") & " el presupuesto"
        & IF(BrechaPeor < 0, ". Mayor exceso: " & NombrePeor & ", con " & FORMAT(ABS(BrechaPeor), "$#,##0,K"))
```

### Titular de Pronóstico de caja

Titular de la página Pronóstico de caja. Reacciona a los controles.

```dax
Titular de Pronóstico de caja =
VAR Minimo = [Caja mínima elegida]
VAR MasBajo = [Punto más bajo de caja]
VAR MesesBajo = [Meses bajo el mínimo]
RETURN
    IF(
        MesesBajo = 0,
        "La caja se mantiene sobre el mínimo de " & FORMAT(Minimo, "$#,##0,K") & ". El punto más bajo es " & FORMAT(MasBajo, "$#,##0,K") & " en " & [Mes del punto más bajo],
        "La caja queda bajo el mínimo de " & FORMAT(Minimo, "$#,##0,K") & " durante " & MesesBajo & IF(MesesBajo = 1, " mes", " meses") & ". El punto más bajo es " & FORMAT(MasBajo, "$#,##0,K") & " en " & [Mes del punto más bajo]
    )
```

### Titular de Cobranza

Titular de la página Cobranza.

```dax
Titular de Cobranza =
VAR MontoVencido = [Vencido]
VAR TresPrimeros = CALCULATE([Vencido], TOPN(3, ALL(Cliente), [Vencido], DESC))
RETURN
    FORMAT(MontoVencido, "$#,##0,K") & " está vencido, el " & FORMAT([Vencido %], "0%") & " de lo que deben los clientes. Tres clientes concentran el " & FORMAT(DIVIDE(TresPrimeros, MontoVencido), "0%")
```

### Titular de Precisión

Titular de la página Precisión.

```dax
Titular de Precisión =
VAR Que = SELECTEDVALUE('Prueba del pronóstico'[Concepto], "Ingresos")
VAR Meses = SELECTEDVALUE('Prueba del pronóstico'[Meses de anticipación])
VAR Horizonte = IF(ISBLANK(Meses), "En promedio", "A " & Meses & IF(Meses = 1, " mes", " meses"))
RETURN
    IF(
        Que = "Ingresos",
        Horizonte & ", el pronóstico de ingresos falla por " & FORMAT([Error en ingresos, modelo], "0.0%") & ". El año pasado más crecimiento falla por " & FORMAT([Error en ingresos, regla simple], "0.0%"),
        Horizonte & ", el pronóstico de caja falla por " & FORMAT([Error promedio, modelo], "$#,##0,K") & ". Suponer que nada cambia falla por " & FORMAT([Error promedio, regla simple], "$#,##0,K")
    )
```

### Fecha del informe

Línea que va debajo de cada titular.

```dax
Fecha del informe =
VAR UltimoCierre = CALCULATE(MAX('Libro mayor'[Mes]), REMOVEFILTERS())
RETURN
    "Altura Coffee Supply  |  Dólares  |  Cierre de " & FORMAT(UltimoCierre, "mmmm", "es-ES") & " de " & YEAR(UltimoCierre)
```
