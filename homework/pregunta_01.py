# pylint: disable=line-too-long
"""
Escriba el codigo que ejecute la accion solicitada.
"""
import os
import pandas as pd
import matplotlib.pyplot as plt


def pregunta_01():
    """
    El archivo `files//shipping-data.csv` contiene información sobre los envios
    de productos de una empresa. Cree un dashboard estático en HTML que
    permita visualizar los siguientes campos:

    * `Warehouse_block`

    * `Mode_of_Shipment`

    * `Customer_rating`

    * `Weight_in_gms`

    El dashboard generado debe ser similar a este:

    https://github.com/jdvelasq/LAB_matplotlib_dashboard/blob/main/shipping-dashboard-example.png

    Para ello, siga las instrucciones dadas en el siguiente video:

    https://youtu.be/AgbWALiAGVo

    Tenga en cuenta los siguientes cambios respecto al video:

    * El archivo de datos se encuentra en la carpeta `data`.

    * Todos los archivos debe ser creados en la carpeta `docs`.

    * Su código debe crear la carpeta `docs` si no existe.

    """
    # Create docs directory if it doesn't exist
    os.makedirs("docs", exist_ok=True)

    # Read the CSV file
    df = pd.read_csv("files/input/shipping-data.csv")

    # 1. Shipping per warehouse (Warehouse_block)
    warehouse_counts = df["Warehouse_block"].value_counts().sort_index()
    plt.figure(figsize=(10, 6))
    warehouse_counts.plot(kind="bar", color="steelblue")
    plt.title("Shipping per Warehouse", fontsize=16, fontweight="bold")
    plt.xlabel("Warehouse Block", fontsize=12)
    plt.ylabel("Number of Shipments", fontsize=12)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("docs/shipping_per_warehouse.png", dpi=150, bbox_inches="tight")
    plt.close()

    # 2. Mode of shipment
    mode_counts = df["Mode_of_Shipment"].value_counts()
    plt.figure(figsize=(10, 6))
    mode_counts.plot(kind="bar", color="coral")
    plt.title("Mode of Shipment", fontsize=16, fontweight="bold")
    plt.xlabel("Mode of Shipment", fontsize=12)
    plt.ylabel("Number of Shipments", fontsize=12)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("docs/mode_of_shipment.png", dpi=150, bbox_inches="tight")
    plt.close()

    # 3. Average customer rating
    rating_counts = df["Customer_rating"].value_counts().sort_index()
    plt.figure(figsize=(10, 6))
    rating_counts.plot(kind="bar", color="mediumseagreen")
    plt.title("Average Customer Rating", fontsize=16, fontweight="bold")
    plt.xlabel("Customer Rating", fontsize=12)
    plt.ylabel("Number of Shipments", fontsize=12)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("docs/average_customer_rating.png", dpi=150, bbox_inches="tight")
    plt.close()

    # 4. Weight distribution
    plt.figure(figsize=(10, 6))
    plt.hist(df["Weight_in_gms"], bins=50, color="purple", edgecolor="black", alpha=0.7)
    plt.title("Weight Distribution", fontsize=16, fontweight="bold")
    plt.xlabel("Weight (grams)", fontsize=12)
    plt.ylabel("Frequency", fontsize=12)
    plt.tight_layout()
    plt.savefig("docs/weight_distribution.png", dpi=150, bbox_inches="tight")
    plt.close()

    # 5. Create HTML dashboard
    html_content = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Shipping Dashboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
        }
        .dashboard-container {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
            max-width: 1400px;
            margin: 0 auto;
        }
        .chart-container {
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .chart-container img {
            width: 100%;
            height: auto;
            display: block;
        }
        .chart-title {
            font-size: 18px;
            font-weight: bold;
            margin-bottom: 15px;
            color: #333;
        }
    </style>
</head>
<body>
    <h1>Shipping Dashboard</h1>
    <div class="dashboard-container">
        <div class="chart-container">
            <div class="chart-title">Shipping per Warehouse</div>
            <img src="shipping_per_warehouse.png" alt="Shipping per Warehouse">
        </div>
        <div class="chart-container">
            <div class="chart-title">Mode of Shipment</div>
            <img src="mode_of_shipment.png" alt="Mode of Shipment">
        </div>
        <div class="chart-container">
            <div class="chart-title">Average Customer Rating</div>
            <img src="average_customer_rating.png" alt="Average Customer Rating">
        </div>
        <div class="chart-container">
            <div class="chart-title">Weight Distribution</div>
            <img src="weight_distribution.png" alt="Weight Distribution">
        </div>
    </div>
</body>
</html>"""

    with open("docs/index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
