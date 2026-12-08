# Python calculation notebooks

One notebook for each of the 21 worksheets in **Experiment Calculations Vant Hoff-Hysteresis-Kinetics.xlsx**, with the original worksheet order and source data.

## Run

Open any notebook in Jupyter or a Python notebook editor and run all cells. Keep **workbook_model.py** and **workbook_data.json** alongside the notebooks. The calculations and plots use Python’s standard library. The workbook is embedded as inputs and translated expressions, so Excel and the original .xlsx are unnecessary at runtime.

Each notebook has an overrides dictionary for trial inputs. Use (worksheet, cell) as the key. Run the setup cell and the results cells again after changing a value. The master notebooks evaluate linked paper tabs from the same model, so they can be run in any order.

The table views cover the main results. Every populated input or formula cell is available through model.cell, model.table and model.explain. The chart index exposes all saved chart series. Notebook charts use shared styling. Excel’s deliberate #N/A values continue to suppress missing chart points. Hidden rows remain accessible by address.

Snapshot SHA-256 **AA4B231234BE0B62A0BC3144FB44DB45CDE7654CD2938758FD7EA9C6E3AA49D6**.

The package contains 36,115 translated formulas and 141 chart definitions. Saved outputs show the verified workbook baseline. Rerun after changing an input.

## Workbook index

| Notebook | Formulas | Charts |
|---|---:|---:|
| [Thermodynamics Master Sheet](01%20Thermodynamics%20Master%20Sheet.ipynb) | 72 | 0 |
| [Kinetics Master Sheet](02%20Kinetics%20Master%20Sheet.ipynb) | 385 | 0 |
| [P13 Vant Hoff & Hysterisis (MT)](03%20P13%20Vant%20Hoff%20%26%20Hysterisis%20%28MT%29.ipynb) | 46 | 3 |
| [P13 Kinetics (MT)](04%20P13%20Kinetics%20%28MT%29.ipynb) | 1,675 | 6 |
| [P15 Vant Hoff & Hysterisis](05%20P15%20Vant%20Hoff%20%26%20Hysterisis.ipynb) | 40 | 1 |
| [P15 Kinetics](06%20P15%20Kinetics.ipynb) | 3,602 | 14 |
| [P13 Kinetics SDC-JMAK](07%20P13%20Kinetics%20SDC-JMAK.ipynb) | 5,130 | 16 |
| [P15 Kinetics SDC-JMAK](08%20P15%20Kinetics%20SDC-JMAK.ipynb) | 9,834 | 12 |
| [P02 Vant Hoff & Hysterisis](09%20P02%20Vant%20Hoff%20%26%20Hysterisis.ipynb) | 105 | 2 |
| [P04 Hysterisis](10%20P04%20Hysterisis.ipynb) | 97 | 1 |
| [P34 Vant Hoff & Hysterisis](11%20P34%20Vant%20Hoff%20%26%20Hysterisis.ipynb) | 229 | 3 |
| [P35 Vant Hoff](12%20P35%20Vant%20Hoff.ipynb) | 45 | 1 |
| [P01 Vant Hoff](13%20P01%20Vant%20Hoff.ipynb) | 1,951 | 1 |
| [P02 Kinetics](14%20P02%20Kinetics.ipynb) | 465 | 2 |
| [P04 Kinetics](15%20P04%20Kinetics.ipynb) | 961 | 12 |
| [P32 Vant Hoff & Hysterisis](16%20P32%20Vant%20Hoff%20%26%20Hysterisis.ipynb) | 115 | 3 |
| [P32 Kinetics](17%20P32%20Kinetics.ipynb) | 5,253 | 16 |
| [P07 Vant Hoff & Hysterisis](18%20P07%20Vant%20Hoff%20%26%20Hysterisis.ipynb) | 522 | 3 |
| [P36 Kinetics](19%20P36%20Kinetics.ipynb) | 518 | 22 |
| [P37 Vant Hoff & Hysterisis](20%20P37%20Vant%20Hoff%20%26%20Hysterisis.ipynb) | 273 | 3 |
| [P37 Kinetics](21%20P37%20Kinetics.ipynb) | 4,797 | 20 |
