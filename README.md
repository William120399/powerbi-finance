# Dashboard financiero con pronóstico de caja a 12 meses

Un informe de Power BI que le muestra a una empresa cómo va frente al presupuesto, por qué cambió su utilidad y si le faltará caja en el próximo año.

![Página Resumen](docs/images/resumen.png)

*Altura Coffee Supply es una empresa inventada. Todas las cifras, clientes y facturas de este repositorio son ficticias.*

## Qué responde

| Página | Pregunta |
|---|---|
| **Resumen** | ¿Vamos por encima o por debajo del presupuesto, y por qué? |
| **Resultados** | ¿Qué líneas del estado de resultados cambiaron frente al presupuesto y al año pasado? |
| **Gastos** | ¿Qué área y qué cuenta se pasaron, y en qué mes? |
| **Pronóstico de caja** | ¿Hasta dónde bajará la caja en 12 meses, y qué pasa si caen las ventas o los clientes pagan tarde? |
| **Cobranza** | ¿Quién nos debe, con cuánto atraso y a quién llamar primero? |
| **Precisión** | ¿Cuánto se ha equivocado el pronóstico en el pasado? |

![Página Pronóstico de caja](docs/images/pronostico-de-caja.png)

Los cuatro controles de la página de caja cambian las ventas, el margen, los días de cobro y la caja mínima que quieres mantener. El gráfico, las cifras clave y el titular se recalculan. Aquí los clientes tardan 10 días más en pagar y el punto más bajo pasa de $338K a $67K:

![Pronóstico de caja con clientes que pagan 10 días más tarde](docs/images/escenario-pago-tardio.png)

<details>
<summary>Ver las otras cuatro páginas</summary>

![Página Resultados](docs/images/resultados.png)
![Página Gastos](docs/images/gastos.png)
![Página Cobranza](docs/images/cobranza.png)
![Página Precisión](docs/images/precision.png)

</details>

## Cómo abrirlo

Necesitas [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop), que es gratuito y funciona en Windows.

- **Lo más rápido:** descarga `DashboardFinanciero.pbix` y ábrelo. Los datos ya vienen dentro.
- **Desde el código:** clona el repositorio, abre `DashboardFinanciero.pbip` y pulsa **Actualizar**. Si Power BI pregunta cómo conectarse, elige **Anónimo**. Si la primera actualización se detiene con un aviso de referencia cíclica, actualiza otra vez. Los datos se leen de los archivos CSV de este repositorio. Para usar una copia local, cambia el parámetro `CarpetaDatos` por la ruta de tu carpeta `data`.

## ¿Qué tan bueno es el pronóstico?

El modelo se volvió a ejecutar como si fuera cada mes entre junio de 2024 y octubre de 2026, solo con lo que se sabía en esa fecha, y se comparó con lo que pasó después.

| Meses hacia adelante | Ingresos: este modelo | Ingresos: año pasado más crecimiento | Caja: este modelo | Caja: suponer que no cambia |
|---|---|---|---|---|
| 1 a 3 | 3.5% | 4.3% | $32K | $60K |
| 4 a 6 | 4.0% | 4.6% | $46K | $109K |
| 7 a 12 | 4.6% | 4.5% | $62K | $76K |

Es el error promedio, así que menos es mejor. En ingresos, el modelo supera a una regla simple durante los primeros seis meses y después solo la iguala. La banda sombreada del gráfico de caja es el rango que contuvo la cifra real en cerca de 8 de cada 10 pronósticos pasados. Los resultados vienen de datos inventados, así que con cuentas reales serán distintos.

## Qué hay dentro

```
├── DashboardFinanciero.pbix            listo para abrir, con los datos incluidos
├── DashboardFinanciero.pbip            el mismo informe como proyecto de Power BI
├── DashboardFinanciero.Report/         páginas, gráficos y tema de colores (PBIR)
├── DashboardFinanciero.SemanticModel/  tablas, relaciones y DAX (TMDL)
├── data/                               libro mayor, presupuesto, caja, facturas y pronóstico (CSV)
├── pronostico/
│   ├── generar_datos.py                crea la empresa inventada
│   └── pronostico.py                   pronóstico a 12 meses y prueba de precisión
└── docs/
    ├── modelo-de-datos.md              las tablas y cómo se conectan
    └── medidas.md                      cada medida, explicada
```

- **Modelo en estrella** con 13 relaciones de una sola dirección, un grupo de cálculo para ver el mes, el acumulado del año o los últimos 12 meses, y [69 medidas documentadas](docs/medidas.md).
- **Titulares que se escriben solos.** El título de cada página es una medida DAX que dice el hallazgo del mes que elijas.
- **Puente de EBITDA** que separa la diferencia con el presupuesto en volumen de ventas, margen y gastos, y cuadra exacto.
- **Proyecto en texto**, así que cada cambio en una medida o un gráfico se puede revisar en Git.

## Cómo adaptarlo a tus datos

El informe necesita un reporte del libro mayor, un presupuesto, los movimientos de banco y la lista de facturas pendientes. Ponlos con las columnas descritas en [docs/modelo-de-datos.md](docs/modelo-de-datos.md) y ejecuta:

```
pip install -r pronostico/requirements.txt
python pronostico/pronostico.py
```

Después edita las listas de áreas y productos del modelo y pulsa **Actualizar** en Power BI.

## Licencia

[MIT](LICENSE)

[Read in English](README.en.md)
