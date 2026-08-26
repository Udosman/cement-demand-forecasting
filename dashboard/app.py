from dash import Dash, html, dcc, Input, Output, dash_table
import pandas as pd
import plotly.express as px

# Load inventory recommendations
data_path = "outputs/inventory_recommendations.csv"
df = pd.read_csv(data_path, parse_dates=["date"])

# Key metrics
total_records = len(df)
reorder_count = (df["reorder_required"] == "Reorder").sum()
no_reorder_count = (df["reorder_required"] == "No reorder").sum()
data_review_count = (df["reorder_required"] == "Data review").sum()
total_recommended_delivery = df["recommended_delivery_tonnes"].sum()

# Site list
site_options = sorted(df["site_id"].unique())

app = Dash(__name__)

app.layout = html.Div([

    html.H1("Cement Demand Forecasting & Inventory Dashboard"),

    html.P(
        "Decision-support dashboard for cement demand forecasting "
        "and inventory replenishment planning."
    ),

    html.H2("Key Inventory Planning Indicators"),

    html.Div([
        html.Div([
            html.H3("Total Site-Day Records"),
            html.P(f"{total_records:,}")
        ]),

        html.Div([
            html.H3("Reorder Alerts"),
            html.P(f"{reorder_count:,}")
        ]),

        html.Div([
            html.H3("No Reorder"),
            html.P(f"{no_reorder_count:,}")
        ]),

        html.Div([
            html.H3("Data Review Alerts"),
            html.P(f"{data_review_count:,}")
        ]),

        html.Div([
            html.H3("Recommended Deliveries"),
            html.P(f"{total_recommended_delivery:,.2f} tonnes")
        ])
    ]),

    html.H2("Site-Level Demand Forecast"),

    html.Label("Select Construction Site"),

    dcc.Dropdown(
        id="site-dropdown",
        options=[
            {"label": site, "value": site}
            for site in site_options
        ],
        value=site_options[0],
        clearable=False
    ),

    dcc.Graph(
        id="forecast-chart"
    ),

    html.H2("Site-Level Reorder Recommendations"),

    dcc.Graph(
        id="reorder-chart"
    ),

    html.H2("Inventory Decision Table"),

    dash_table.DataTable(
        id="inventory-table",
        columns=[
            {"name": "Date", "id": "date"},
            {"name": "Opening Inventory (t)", "id": "opening_inventory_tonnes"},
            {"name": "Required Stock (t)", "id": "required_stock_tonnes"},
            {"name": "Silo Capacity (t)", "id": "silo_capacity"},
            {"name": "Recommended Delivery (t)", "id": "recommended_delivery_tonnes"},
            {"name": "Decision", "id": "reorder_required"}
        ],
        page_size=10,
        style_table={"overflowX": "auto"},
        style_cell={
            "textAlign": "center",
            "padding": "8px"
        },
        style_header={
            "fontWeight": "bold"
        }
    )
])


@app.callback(
    Output("forecast-chart", "figure"),
    Input("site-dropdown", "value")
)
def update_forecast_chart(selected_site):

    site_df = df[
        df["site_id"] == selected_site
    ].copy()

    chart_df = site_df[
        [
            "date",
            "consumed_tonnes",
            "operational_forecast",
            "weather_forecast"
        ]
    ].melt(
        id_vars="date",
        var_name="Series",
        value_name="Tonnes"
    )

    figure = px.line(
        chart_df,
        x="date",
        y="Tonnes",
        color="Series",
        title=f"Actual vs Forecast Cement Demand — {selected_site}"
    )

    figure.update_layout(
        xaxis_title="Date",
        yaxis_title="Cement Demand (tonnes)"
    )

    return figure


@app.callback(
    Output("reorder-chart", "figure"),
    Input("site-dropdown", "value")
)
def update_reorder_chart(selected_site):

    site_df = df[
        df["site_id"] == selected_site
    ].copy()

    figure = px.bar(
        site_df,
        x="date",
        y="recommended_delivery_tonnes",
        title=f"Recommended Cement Deliveries — {selected_site}",
        labels={
            "date": "Date",
            "recommended_delivery_tonnes": "Recommended Delivery (tonnes)"
        }
    )

    return figure


@app.callback(
    Output("inventory-table", "data"),
    Input("site-dropdown", "value")
)
def update_inventory_table(selected_site):

    site_df = df[
        df["site_id"] == selected_site
    ].copy()

    table_df = site_df[
        [
            "date",
            "opening_inventory_tonnes",
            "required_stock_tonnes",
            "silo_capacity",
            "recommended_delivery_tonnes",
            "reorder_required"
        ]
    ].copy()

    table_df["date"] = table_df["date"].dt.strftime("%Y-%m-%d")

    numeric_cols = [
        "opening_inventory_tonnes",
        "required_stock_tonnes",
        "recommended_delivery_tonnes"
    ]

    table_df[numeric_cols] = table_df[numeric_cols].round(2)

    return table_df.to_dict("records")


if __name__ == "__main__":
    app.run(
    host="0.0.0.0",
    port=8050,
    debug=False
)