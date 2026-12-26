# Finance dashboard with a 12-month cash forecast

A Power BI report that shows a small company where it stands against budget, why profit moved, and whether it will run short of cash in the next year. The report itself is in Spanish.

![Overview page](docs/images/resumen.png)

*Altura Coffee Supply is an invented company. Every figure, customer and invoice in this repository is made up.*

## What it answers

| Page | Question |
|---|---|
| **Resumen** (overview) | Are we ahead of or behind budget, and what caused it? |
| **Resultados** (profit and loss) | Which lines of the income statement moved, against budget and last year? |
| **Gastos** (spending) | Which department and account went over, and when? |
| **Pronóstico de caja** (cash forecast) | How low will cash get in the next 12 months, and what if sales drop or customers pay late? |
| **Cobranza** (receivables) | Who owes us money, how late are they, and who to call first? |
| **Precisión** (forecast accuracy) | How wrong has the forecast been in the past? |

![Cash forecast page](docs/images/pronostico-de-caja.png)

The four sliders on the cash page change sales, margin, days to collect and the cash cushion you want to keep. The chart, the key figures and the headline all recalculate. Here customers take 10 more days to pay, and the lowest point drops from $338K to $67K:

![Cash forecast page with customers paying 10 days later](docs/images/escenario-pago-tardio.png)

## Open it

You need [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop), which is free and runs on Windows.

- **Quickest:** download `DashboardFinanciero.pbix` and open it. The data is already inside.
- **From source:** clone the repository, open `DashboardFinanciero.pbip` and press **Refresh**. If Power BI asks how to connect, choose **Anonymous**. If the first refresh stops with a cyclic reference message, refresh once more. To read a local copy of the data, change the `CarpetaDatos` parameter to the path of your `data` folder.

## How good is the forecast?

The model was re-run as if it were each month from June 2024 to October 2026, using only what was known at that date, and compared with what happened next.

| Months ahead | Revenue: this model | Revenue: last year plus growth | Cash: this model | Cash: assume no change |
|---|---|---|---|---|
| 1 to 3 | 3.5% | 4.3% | $32K | $60K |
| 4 to 6 | 4.0% | 4.6% | $46K | $109K |
| 7 to 12 | 4.6% | 4.5% | $62K | $76K |

Average miss, lower is better. For revenue, the model beats a simple rule for the first six months and only matches it after that. The shaded band on the cash chart is the range that held the real figure in about 8 of 10 past forecasts. These results come from invented data, so real accounts will give different ones.

## Use it with your own numbers

The report needs a general ledger export, a budget, bank movements and a list of open invoices. The columns are described in [docs/modelo-de-datos.md](docs/modelo-de-datos.md) and every measure in [docs/medidas.md](docs/medidas.md), both in Spanish.

## License

[MIT](LICENSE)

[Leer en español](README.md)
