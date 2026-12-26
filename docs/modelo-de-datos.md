# Modelo de datos

Un modelo en estrella: las tablas con importes van en el centro y las tablas por las que se filtra van alrededor. Todas las relaciones son de uno a muchos y filtran en una sola dirección.

```mermaid
erDiagram
    CALENDARIO ||--o{ LIBRO_MAYOR : Mes
    CALENDARIO ||--o{ PRESUPUESTO : Mes
    CUENTA ||--o{ LIBRO_MAYOR : "Código de cuenta"
    CUENTA ||--o{ PRESUPUESTO : "Código de cuenta"
    AREA ||--o{ LIBRO_MAYOR : "Área"
    AREA ||--o{ PRESUPUESTO : "Área"
    PRODUCTO ||--o{ LIBRO_MAYOR : Producto
    PRODUCTO ||--o{ PRESUPUESTO : Producto
    CALENDARIO ||--o{ MOVIMIENTOS_DE_CAJA : Mes
    CALENDARIO ||--o{ SALDOS : Mes
    CALENDARIO ||--o{ PRONOSTICO_DE_CAJA : Mes
    CALENDARIO ||--o{ PRUEBA_DEL_PRONOSTICO : Mes
    CLIENTE ||--o{ FACTURAS_PENDIENTES : "ID de cliente"
```

## Archivos que lee el informe

Los importes son números positivos en una sola moneda. Los meses se escriben como el primer día del mes, por ejemplo `2026-11-01`.

| Archivo | Una fila por | Columnas |
|---|---|---|
| `cuentas.csv` | cuenta | Código de cuenta, Cuenta, Rubro |
| `libro_mayor.csv` | mes, cuenta, área y producto | Mes, Código de cuenta, Área, Producto, Importe |
| `presupuesto.csv` | igual que el libro mayor | Mes, Código de cuenta, Área, Producto, Importe |
| `movimientos_caja.csv` | mes y tipo de movimiento | Mes, Flujo de caja, Importe (las salidas van en negativo) |
| `saldos.csv` | mes | Mes, Cuentas por cobrar, Cuentas por pagar, Inventario |
| `clientes.csv` | cliente | ID de cliente, Cliente, Segmento, Plazo de pago |
| `facturas_pendientes.csv` | factura sin pagar | Factura, ID de cliente, Fecha de factura, Fecha de vencimiento, Importe pendiente |

`pronostico.csv` y `prueba_pronostico.csv` los escribe `pronostico/pronostico.py`.

Las ventas y el costo de ventas llevan producto y no llevan área. Los gastos operativos llevan área y no llevan producto. Las listas de áreas y productos están escritas en las tablas Área y Producto del modelo, así que se editan ahí. El puente de EBITDA nombra dos áreas, Logística y Tecnología, en la medida `Valor del puente`.

## Tablas de apoyo

| Tabla | Para qué existe |
|---|---|
| Vista de tiempo | Grupo de cálculo: mes, acumulado del año y últimos 12 meses |
| Estado de resultados | Orden y estilo de las líneas del estado de resultados |
| Causa del puente, Escenario del puente | Pasos del puente de EBITDA |
| Cambio en ventas, Cambio en margen, Cambio en días de cobro, Caja mínima | Los cuatro controles de la página de caja |
| _Medidas | Contiene todas las medidas |
