"""Pronostica ingresos y caja para los próximos 12 meses, y mide qué tan bueno es.

    python pronostico/pronostico.py

Lee los archivos CSV de data/ y escribe dos más:

    pronostico.csv         los próximos 12 meses, línea por línea, con un rango de 80% para la caja
    prueba_pronostico.csv  el mismo modelo ejecutado en fechas pasadas, junto a lo que pasó de verdad

Método
    Ingresos  promedio de tres modelos simples por producto: suavizado exponencial
              con tendencia amortiguada, tendencia log-lineal con estacionalidad
              mensual, y el mes del año pasado más el crecimiento reciente.
    Caja      se construye a partir de sus causas (margen bruto, gastos, días de
              cobro, días de pago a proveedores, inventario), no se extrapola del
              saldo del banco.
    Rango     el error dentro del cual quedaron 8 de cada 10 pronósticos pasados,
              medido en la prueba para cada plazo. No supone una campana de Gauss.
"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

DATA = Path(__file__).resolve().parents[1] / "data"
HORIZON = 12
FIRST_ORIGIN = 30  # meses de historia antes de la primera prueba
TAX_RATE, LOAN = 0.27, 9_500
DAYS = 61  # días de los dos meses con que se miden los días de cobro y de pago
warnings.filterwarnings("ignore")


def load() -> pd.DataFrame:
    """Una fila por mes con todas las series que necesita el modelo."""
    gl = pd.read_csv(DATA / "libro_mayor.csv", parse_dates=["Mes"], dtype={"Código de cuenta": str})
    accounts = pd.read_csv(DATA / "cuentas.csv", dtype={"Código de cuenta": str})
    gl = gl.merge(accounts, on="Código de cuenta")
    sales = gl[gl["Rubro"] == "Ingresos"].pivot_table(index="Mes", columns="Producto", values="Importe", aggfunc="sum")
    cost = gl[gl["Rubro"] == "Costo de ventas"].pivot_table(index="Mes", columns="Producto", values="Importe", aggfunc="sum")
    lines = gl.pivot_table(index="Mes", columns="Rubro", values="Importe", aggfunc="sum")
    cash = pd.read_csv(DATA / "movimientos_caja.csv", parse_dates=["Mes"])
    capex = -cash[cash["Flujo de caja"] == "Inversión"].set_index("Mes")["Importe"]
    out = pd.concat({"sales": sales, "cost": cost}, axis=1)
    out.columns = [f"{a}:{b}" for a, b in out.columns]
    out["opex"], out["depreciation"], out["interest"] = lines["Gastos operativos"], lines["Depreciación"], lines["Intereses"]
    out["capex"] = capex.reindex(out.index).fillna(0)
    out["cash"] = cash.groupby("Mes")["Importe"].sum().cumsum()
    return out.join(pd.read_csv(DATA / "saldos.csv", parse_dates=["Mes"]).set_index("Mes"))


def smoothing(y: np.ndarray, steps: int) -> np.ndarray:
    fit = ExponentialSmoothing(np.log(y), trend="add", damped_trend=True, seasonal="add", seasonal_periods=12,
                               initialization_method="estimated").fit()
    return np.exp(fit.forecast(steps))


def loglinear(y: np.ndarray, steps: int) -> np.ndarray:
    """Tendencia más estacionalidad mensual. Los meses recientes pesan más (vida media de 18 meses)."""
    n = len(y)
    t = np.arange(n + steps)
    x = np.column_stack([t / 12, np.eye(12)[t % 12]])
    w = np.sqrt(0.5 ** ((n - 1 - t[:n]) / 18))
    ridge = np.diag([0.0] + [0.02] * 12)
    a, b = x[:n] * w[:, None], np.log(y) * w
    centre = np.average(np.log(y), weights=w**2)
    beta = np.linalg.solve(a.T @ a + ridge, a.T @ (b - centre * w))
    return np.exp(centre + x[n:] @ beta)


def last_year(y: np.ndarray, steps: int) -> np.ndarray:
    """El mismo mes del año pasado, más el crecimiento de los últimos 12 meses."""
    growth = y[-12:].sum() / y[-24:-12].sum()
    return np.array([y[len(y) - 12 + i % 12] * growth ** (1 + i // 12) for i in range(steps)])


def project(h: pd.DataFrame, steps: int = HORIZON) -> pd.DataFrame:
    """Proyecta ingresos, costos y caja usando solo los meses de h."""
    products = [c.split(":")[1] for c in h.columns if c.startswith("sales:")]
    future = pd.date_range(h.index[-1] + pd.offsets.MonthBegin(), periods=steps, freq="MS")
    revenue, cost = np.zeros(steps), np.zeros(steps)
    for p in products:
        y = h[f"sales:{p}"].to_numpy(float)
        path = (smoothing(y, steps) + loglinear(y, steps) + last_year(y, steps)) / 3
        revenue += path
        cost += path * h[f"cost:{p}"].tail(3).sum() / h[f"sales:{p}"].tail(3).sum()

    total = h.filter(like="sales:").sum(axis=1).to_numpy(float)
    total_cost = h.filter(like="cost:").sum(axis=1).to_numpy(float)
    opex = h.opex.tail(6).mean() * 1.0035 ** (np.arange(1, steps + 1) + 2.5)

    # Capital de trabajo. Los días se miden sobre dos meses de movimiento, igual que en el dashboard.
    two_months = lambda x: x[1:] + x[:-1]
    stock = h["Inventario"].to_numpy(float)
    bought = total_cost[1:] + np.diff(stock)
    collection_days = (h["Cuentas por cobrar"].to_numpy()[1:] / two_months(total))[-4:].mean() * DAYS
    supplier_days = (h["Cuentas por pagar"].to_numpy()[2:] / two_months(bought))[-6:].mean() * DAYS
    cover = (stock[:-1] / total_cost[1:])[-12:].mean()  # inventario como parte del costo del mes siguiente
    next_cost = np.append(cost[1:], cost[-1] * cost[-1] / cost[-2])
    inventory = cover * next_cost
    purchases = cost + np.diff(np.append(stock[-1], inventory))
    receivables = collection_days / DAYS * two_months(np.append(total[-1], revenue))
    payables = supplier_days / DAYS * two_months(np.append(bought[-1], purchases))

    collections = revenue - np.diff(np.append(h["Cuentas por cobrar"].iloc[-1], receivables))
    suppliers = purchases - np.diff(np.append(h["Cuentas por pagar"].iloc[-1], payables))
    depreciation = np.full(steps, h.depreciation.iloc[-1], float)
    interest = np.maximum(h.interest.iloc[-1] - (h.interest.iloc[-13] - h.interest.iloc[-1]) / 12 * np.arange(1, steps + 1), 0)
    tax = np.maximum(revenue - cost - opex - depreciation - interest, 0) * TAX_RATE
    capex = np.full(steps, h.capex.tail(24).mean())
    change = collections - suppliers - opex - tax - interest - LOAN - capex
    return pd.DataFrame({
        "Ingresos": revenue, "Costo de ventas": cost, "Gastos operativos": opex, "Cobros": collections, "Proveedores": suppliers,
        "Impuestos": tax, "Servicio de deuda": interest + LOAN, "Inversión": capex, "Cuentas por cobrar": receivables,
        "Cuentas por pagar": payables, "Inventario": inventory, "Compras": purchases,
        "Caja final": h.cash.iloc[-1] + np.cumsum(change),
    }, index=pd.Index(future, name="Mes"))


def backtest(h: pd.DataFrame) -> pd.DataFrame:
    """Se ubica en cada mes pasado, pronostica los 12 siguientes y compara con las cifras reales."""
    actual_revenue = h.filter(like="sales:").sum(axis=1)
    rows = []
    for origin in range(FIRST_ORIGIN, len(h)):
        known = h.iloc[:origin]
        forecast = project(known)
        rule = last_year(actual_revenue[known.index].to_numpy(float), HORIZON)  # la regla simple que hay que superar
        for step, month in enumerate(forecast.index, start=1):
            if month not in h.index:
                break
            rows.append((known.index[-1], month, step, "Ingresos", forecast["Ingresos"][month], rule[step - 1], actual_revenue[month]))
            rows.append((known.index[-1], month, step, "Caja final", forecast["Caja final"][month], known.cash.iloc[-1], h.cash[month]))
    return pd.DataFrame(rows, columns=["Fecha del pronóstico", "Mes", "Meses de anticipación", "Concepto", "Modelo", "Regla simple", "Real"])


def main() -> None:
    history = load()
    test = backtest(history)
    result = project(history)

    cash = test[test["Concepto"] == "Caja final"]
    miss = (cash["Modelo"] - cash["Real"]).abs().groupby(cash["Meses de anticipación"]).quantile(0.8, interpolation="higher")
    spread = miss.cummax().to_numpy()  # nunca más angosto cuanto más lejos
    result["Caja límite inferior"], result["Caja límite superior"] = result["Caja final"] - spread, result["Caja final"] + spread

    result.round(0).astype(int).to_csv(DATA / "pronostico.csv", date_format="%Y-%m-%d", lineterminator="\n")
    test.round(0).astype({"Modelo": int, "Regla simple": int, "Real": int}).to_csv(
        DATA / "prueba_pronostico.csv", index=False, date_format="%Y-%m-%d", lineterminator="\n")

    for name, group in test.groupby("Concepto"):
        for label, part in (("1-3", group[group["Meses de anticipación"] <= 3]), ("4-6", group[group["Meses de anticipación"].between(4, 6)]), ("7-12", group[group["Meses de anticipación"] > 6])):
            e, s = (part["Modelo"] - part["Real"]).abs(), (part["Regla simple"] - part["Real"]).abs()
            if name == "Ingresos":
                print(f"Ingresos, {label} meses adelante: error de {e.sum() / part.Real.sum():.1%} (año pasado más crecimiento: {s.sum() / part.Real.sum():.1%})")
            else:
                print(f"Caja, {label} meses adelante: error de ${e.mean():,.0f} (suponer que no cambia: ${s.mean():,.0f})")
    low = result["Caja final"].idxmin()
    print(f"Caja proyectada más baja: ${result['Caja final'].min():,.0f} en {low:%Y-%m}")


if __name__ == "__main__":
    main()
