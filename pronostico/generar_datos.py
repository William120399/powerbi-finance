"""Crea los datos de muestra del dashboard financiero.

Todo es inventado. La empresa, "Altura Coffee Supply", no existe y sus clientes
tampoco. Las semillas son fijas, así que los archivos salen idénticos cada vez.

    python pronostico/generar_datos.py

Escribe los archivos CSV de data/ y comprueba que cuadran entre sí.
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
START = "2022-01-01"
CLOSED = 59  # enero de 2022 a noviembre de 2026
N = CLOSED + 1  # un mes extra, para calcular la última compra de inventario

PRODUCTS = {
    # base mensual, crecimiento, margen bruto, ruido y estacionalidad (pico en el invierno del hemisferio sur)
    "Café en grano": (262e3, 0.0072, 0.385, 0.025, [0.90, 0.88, 0.95, 1.01, 1.09, 1.15, 1.16, 1.10, 1.02, 0.95, 0.91, 0.88]),
    "Equipos": (118e3, 0.0045, 0.33, 0.06, [0.82, 0.86, 1.00, 1.12, 1.18, 1.14, 1.06, 1.00, 0.96, 0.93, 0.95, 0.98]),
    "Servicio técnico": (38e3, 0.0125, 0.62, 0.02, [0.97, 0.96, 0.98, 1.00, 1.03, 1.04, 1.04, 1.03, 1.01, 0.99, 0.98, 0.97]),
}
BUDGET_GROWTH = {"Café en grano": 1.10, "Equipos": 1.07, "Servicio técnico": 1.14}
DEPARTMENTS = {"Ventas": 54e3, "Marketing": 21e3, "Logística": 24e3, "Tecnología": 13e3, "Administración": 33e3}

# Cómo se reparte el gasto de cada área entre las cuentas del libro mayor
ACCOUNT_MIX = {
    "Ventas": {"6100": 0.74, "6200": 0.14, "6700": 0.12},
    "Marketing": {"6100": 0.38, "6300": 0.52, "6700": 0.10},
    "Logística": {"6100": 0.41, "6400": 0.47, "6600": 0.12},
    "Tecnología": {"6100": 0.35, "6500": 0.55, "6700": 0.10},
    "Administración": {"6100": 0.52, "6600": 0.31, "6700": 0.17},
}
ACCOUNTS = [
    ("4100", "Venta de café en grano", "Ingresos"),
    ("4200", "Venta de equipos", "Ingresos"),
    ("4300", "Servicio y mantenimiento", "Ingresos"),
    ("5100", "Costo del café en grano", "Costo de ventas"),
    ("5200", "Costo de equipos", "Costo de ventas"),
    ("5300", "Costo del servicio", "Costo de ventas"),
    ("6100", "Nómina", "Gastos operativos"),
    ("6200", "Viajes y comisiones", "Gastos operativos"),
    ("6300", "Publicidad", "Gastos operativos"),
    ("6400", "Fletes y combustible", "Gastos operativos"),
    ("6500", "Software y hosting", "Gastos operativos"),
    ("6600", "Alquiler y servicios", "Gastos operativos"),
    ("6700", "Honorarios profesionales", "Gastos operativos"),
    ("7100", "Depreciación", "Depreciación"),
    ("7200", "Intereses", "Intereses"),
    ("7300", "Impuesto a la renta", "Impuesto a la renta"),
]
REVENUE_ACCOUNT = {"Café en grano": "4100", "Equipos": "4200", "Servicio técnico": "4300"}
COST_ACCOUNT = {"Café en grano": "5100", "Equipos": "5200", "Servicio técnico": "5300"}

CUSTOMERS = [
    ("Cafeterías Quillhaven", "Cafeterías", 3.4), ("Hoteles Tarnbrook", "Hoteles", 5.6), ("Grupo Ostrel", "Restaurantes", 4.2),
    ("Mercados Merrowick", "Tiendas", 8.8), ("Oficinas Dunlarch", "Oficinas", 2.1), ("Cafés Velmora", "Cafeterías", 6.3),
    ("Alimentos Halvenport", "Tiendas", 7.4), ("Hostales Pellworth", "Hoteles", 3.1), ("Cocinas Sorrelgate", "Restaurantes", 2.6),
    ("Panaderías Brackenlow", "Cafeterías", 3.9), ("Espacios Corvane", "Oficinas", 1.7), ("Resorts Ashmarrow", "Hoteles", 4.8),
    ("Abarrotes Fennimoor", "Tiendas", 6.9), ("Comedores Larkhollow", "Restaurantes", 1.9), ("Tostadores Winterquay", "Cafeterías", 2.8),
    ("Campus Glenvarrow", "Oficinas", 2.4), ("Hotelera Istrane", "Hoteles", 5.1), ("Cafeterías Juniper Falk", "Cafeterías", 2.2),
    ("Tiendas Kestermont", "Tiendas", 7.9), ("Parrillas Marrowdeep", "Restaurantes", 1.6), ("Clínicas Nettlecombe", "Oficinas", 1.3),
    ("Bistrós Orrindale", "Restaurantes", 2.9), ("Lodges Pinecrag", "Hoteles", 2.5), ("Café Ravelstoke", "Cafeterías", 4.4),
    ("Comercial Silverfen", "Tiendas", 5.2), ("Salones Thistlemead", "Cafeterías", 1.5), ("Estudios Umberlight", "Oficinas", 1.1),
    ("Restaurantes Yarrowgate", "Restaurantes", 3.3),
]


def to_integers(parts: np.ndarray, total: int) -> np.ndarray:
    """Redondea las partes a dólares enteros para que sumen exactamente el total."""
    floor = np.floor(parts).astype(int)
    short = int(total - floor.sum())
    order = np.argsort(-(parts - floor))
    floor[order[:short]] += 1
    return floor


def simulate_company() -> dict:
    """Totales mensuales: ingresos, costos, capital de trabajo, caja y presupuesto."""
    rng = np.random.default_rng(2026)
    t = np.arange(N)
    revenue, cost = {}, {}
    for name, (base, growth, margin, noise, season) in PRODUCTS.items():
        level = np.cumsum(rng.normal(growth, 0.010, N))
        shape = np.array(season) / np.mean(season)
        revenue[name] = base * np.exp(level + rng.normal(0, noise, N)) * shape[t % 12]
        if name == "Equipos":
            revenue[name][41:] *= 0.93  # un cliente grande se va en junio de 2025
        m = margin + rng.normal(0, 0.006, N)
        if name == "Café en grano":
            m = m - np.clip((t - 46) / 10, 0, 1) * 0.028  # el café sube de precio desde fines de 2025
        cost[name] = revenue[name] * (1 - m)
    total_revenue, total_cost = sum(revenue.values()), sum(cost.values())

    inflation = 1.0042**t
    opex = {k: v * inflation * (1 + rng.normal(0, 0.025, N)) for k, v in DEPARTMENTS.items()}
    opex["Logística"] += total_revenue * 0.026
    opex["Tecnología"][50:] *= 1.24  # migración de sistemas desde marzo de 2026
    opex["Marketing"][48:] *= 0.90
    total_opex = sum(opex.values())

    budget_revenue = {k: np.full(N, np.nan) for k in PRODUCTS}
    budget_opex = {k: np.full(N, np.nan) for k in DEPARTMENTS}
    for year in (2, 3, 4):
        now, before = slice(year * 12, year * 12 + 12), slice(year * 12 - 12, year * 12)
        for k, (*_, season) in PRODUCTS.items():
            budget_revenue[k][now] = revenue[k][before].sum() * BUDGET_GROWTH[k] * np.array(season) / sum(season)
        for k in DEPARTMENTS:
            budget_opex[k][now] = opex[k][before].mean() * 1.055

    depreciation = np.where(t < 30, 8200, 9400.0)
    interest = np.linspace(5200, 3300, N)
    loan = np.full(N, 9500.0)
    capex = np.where(rng.random(N) < 0.22, rng.uniform(12e3, 30e3, N), rng.uniform(1e3, 5e3, N))
    pretax = total_revenue - total_cost - total_opex - depreciation - interest
    tax = np.where(pretax > 0, pretax * 0.27, 0)

    dso = 46 + np.clip((t - 44) / 14, 0, 1) * 7 + rng.normal(0, 0.9, N)
    dpo = 38 + rng.normal(0, 1.0, N)

    def outstanding(flow, days):
        previous = np.append(flow[0], flow[:-1])
        return flow * np.minimum(days / 30, 1) + previous * np.maximum(days / 30 - 1, 0)

    inventory = np.append(total_cost[1:], total_cost[-1]) * 0.95
    receivables = outstanding(total_revenue, dso)
    purchases = total_cost.copy()
    purchases[1:] += np.diff(inventory)
    payables = outstanding(purchases, dpo)
    collections, suppliers = total_revenue.copy(), total_cost.copy()
    collections[1:] = receivables[:-1] + total_revenue[1:] - receivables[1:]
    suppliers[1:] = payables[:-1] + purchases[1:] - payables[1:]

    whole = lambda x: np.rint(x[:CLOSED]).astype(int) if not np.isnan(x[:CLOSED]).any() else np.rint(x[:CLOSED])
    return dict(
        revenue={k: whole(v) for k, v in revenue.items()}, cost={k: whole(v) for k, v in cost.items()},
        opex={k: whole(v) for k, v in opex.items()},
        budget_revenue={k: whole(v) for k, v in budget_revenue.items()},
        budget_opex={k: whole(v) for k, v in budget_opex.items()},
        depreciation=whole(depreciation), interest=whole(interest), tax=whole(tax), loan=whole(loan), capex=whole(capex),
        collections=whole(collections), suppliers=whole(suppliers),
        receivables=whole(receivables), payables=whole(payables), inventory=whole(inventory),
    )


def split_opex(totals: dict, months: pd.DatetimeIndex, first: int, rng, noise: float) -> list:
    rows = []
    for department, mix in ACCOUNT_MIX.items():
        codes, share = list(mix), np.array(list(mix.values()))
        for i in range(first, CLOSED):
            total = int(totals[department][i])
            weight = share * (1 + rng.normal(0, noise, len(share)))
            for code, amount in zip(codes, to_integers(total * weight / weight.sum(), total)):
                rows.append((months[i], code, department, "", amount))
    return rows


def open_invoices(balance: int, rng) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Facturas pendientes en la fecha de cierre. Suman el saldo por cobrar."""
    closing = pd.Timestamp("2026-11-30")
    customers = pd.DataFrame(CUSTOMERS, columns=["Cliente", "Segmento", "weight"])
    customers.insert(0, "ID de cliente", [f"C{i + 1:03d}" for i in range(len(customers))])
    customers["Plazo de pago"] = customers.Segmento.map({"Cafeterías": 30, "Restaurantes": 30, "Oficinas": 30, "Hoteles": 45, "Tiendas": 45})
    slow = {"Alimentos Halvenport", "Hotelera Istrane", "Grupo Ostrel", "Restaurantes Yarrowgate"}

    rows = []
    for c in customers.itertuples():
        odds, fade = (0.95, 48) if c.Cliente in slow else (0.42, 15)
        for age in range(1, 131):
            if rng.random() > 0.17:
                continue
            days_late = age - c[5]
            # las facturas dentro del plazo siguen abiertas; las vencidas quedan con probabilidad decreciente
            still_open = 1.0 if days_late <= 0 else odds * np.exp(-days_late / fade)
            if rng.random() < still_open:
                rows.append((c[1], closing - pd.Timedelta(days=age), c.weight * rng.uniform(0.5, 1.6)))
    inv = pd.DataFrame(rows, columns=["ID de cliente", "Fecha de factura", "size"]).sort_values("Fecha de factura", ignore_index=True)
    inv["Importe pendiente"] = to_integers((inv["size"] / inv["size"].sum() * balance).to_numpy(), balance)
    terms = inv["ID de cliente"].map(customers.set_index("ID de cliente")["Plazo de pago"])
    inv["Fecha de vencimiento"] = inv["Fecha de factura"] + pd.to_timedelta(terms, unit="D")
    inv.insert(0, "Factura", [f"INV-{26000 + i * 7}" for i in range(len(inv))])
    return customers.drop(columns="weight"), inv[["Factura", "ID de cliente", "Fecha de factura", "Fecha de vencimiento", "Importe pendiente"]]


def main() -> None:
    DATA.mkdir(exist_ok=True)
    company = simulate_company()
    months = pd.date_range(START, periods=CLOSED, freq="MS")
    rng = np.random.default_rng(7)

    # Libro mayor, importes reales
    ledger = []
    for product in PRODUCTS:
        for i in range(CLOSED):
            ledger.append((months[i], REVENUE_ACCOUNT[product], "", product, company["revenue"][product][i]))
            ledger.append((months[i], COST_ACCOUNT[product], "", product, company["cost"][product][i]))
    ledger += split_opex(company["opex"], months, 0, rng, 0.05)
    for code, key in (("7100", "depreciation"), ("7200", "interest"), ("7300", "tax")):
        ledger += [(months[i], code, "", "", company[key][i]) for i in range(CLOSED)]
    columns = ["Mes", "Código de cuenta", "Área", "Producto", "Importe"]
    actuals = pd.DataFrame(ledger, columns=columns)

    # Presupuesto, desde 2024
    plan = []
    for i in range(24, CLOSED):
        year = i // 12
        gross = 0
        for product, (_, _, margin, _, _) in PRODUCTS.items():
            sales = int(company["budget_revenue"][product][i])
            cost = int(round(sales * (1 - margin)))
            gross += sales - cost
            plan.append((months[i], REVENUE_ACCOUNT[product], "", product, sales))
            plan.append((months[i], COST_ACCOUNT[product], "", product, cost))
        opex = sum(int(company["budget_opex"][d][i]) for d in DEPARTMENTS)
        depreciation = int(company["depreciation"][year * 12 - 1])
        interest = int(company["interest"][i])
        plan.append((months[i], "7100", "", "", depreciation))
        plan.append((months[i], "7200", "", "", interest))
        plan.append((months[i], "7300", "", "", int(round(max(gross - opex - depreciation - interest, 0) * 0.27))))
    plan += split_opex(company["budget_opex"], months, 24, rng, 0.0)
    budget = pd.DataFrame(plan, columns=columns)

    # Movimientos de caja. Lo que entra es positivo y lo que sale, negativo.
    opex_total = sum(company["opex"].values())
    flows = {
        "Cobros": company["collections"], "Proveedores": -company["suppliers"], "Gastos operativos": -opex_total,
        "Impuestos": -company["tax"], "Servicio de deuda": -(company["interest"] + company["loan"]), "Inversión": -company["capex"],
    }
    cash = [(months[0], "Saldo inicial", 520_000)]
    cash += [(months[i], name, values[i]) for i in range(1, CLOSED) for name, values in flows.items()]
    cash = pd.DataFrame(cash, columns=["Mes", "Flujo de caja", "Importe"])

    balances = pd.DataFrame({
        "Mes": months, "Cuentas por cobrar": company["receivables"], "Cuentas por pagar": company["payables"], "Inventario": company["inventory"],
    })
    customers, invoices = open_invoices(int(company["receivables"][-1]), rng)
    accounts = pd.DataFrame(ACCOUNTS, columns=["Código de cuenta", "Cuenta", "Rubro"])

    files = {"libro_mayor": actuals, "presupuesto": budget, "movimientos_caja": cash, "saldos": balances,
             "cuentas": accounts, "clientes": customers, "facturas_pendientes": invoices}
    for name, frame in files.items():
        frame.to_csv(DATA / f"{name}.csv", index=False, date_format="%Y-%m-%d", lineterminator="\n")

    # Comprobaciones
    revenue = actuals[actuals["Código de cuenta"].str.startswith("4")].groupby("Mes").Importe.sum().to_numpy()
    moved = company["receivables"][:-1] + revenue[1:] - company["receivables"][1:]
    assert np.abs(moved - company["collections"][1:]).max() <= 3, "lo que deben los clientes no cuadra de un mes a otro"
    assert invoices["Importe pendiente"].sum() == company["receivables"][-1], "las facturas no cuadran con el saldo"
    assert actuals[actuals["Código de cuenta"].str.startswith("6")].Importe.sum() == opex_total.sum(), "el reparto de gastos no suma"
    print(f"{len(actuals):,} líneas de libro mayor, {len(budget):,} de presupuesto, {len(invoices)} facturas pendientes")
    print(f"Caja final, noviembre de 2026: ${cash.Importe.sum():,.0f}. Todo cuadra.")


if __name__ == "__main__":
    main()
