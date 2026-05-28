from flask import Flask, render_template
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

app = Flask(__name__)

ACOES = {
    "Petrobras": "PETR4.SA",
    "Itaú": "ITUB4.SA",
    "Vale": "VALE3.SA",
}

CORES = {
    "Petrobras": "#009B3A",
    "Itaú": "#EC7000",
    "Vale": "#005CA9",
}


def buscar_dados():
    dados = {}
    for nome, ticker in ACOES.items():
        df = yf.download(ticker, start="2025-01-01", auto_adjust=True, progress=False)
        if not df.empty:
            dados[nome] = df
    return dados


def grafico_preco(dados):
    fig = go.Figure()
    for nome, df in dados.items():
        fig.add_trace(go.Scatter(
            x=df.index,
            y=df["Close"].squeeze(),
            name=nome,
            line=dict(color=CORES[nome], width=2),
            hovertemplate="%{y:.2f} R$<extra>" + nome + "</extra>",
        ))
    fig.update_layout(
        title="Preço de Fechamento (R$)",
        xaxis_title="Data",
        yaxis_title="Preço (R$)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
        template="plotly_white",
    )
    return fig.to_html(full_html=False)


def grafico_variacao(dados):
    fig = go.Figure()
    for nome, df in dados.items():
        close = df["Close"].squeeze()
        variacao = ((close / close.iloc[0]) - 1) * 100
        fig.add_trace(go.Scatter(
            x=df.index,
            y=variacao,
            name=nome,
            line=dict(color=CORES[nome], width=2),
            hovertemplate="%{y:.2f}%<extra>" + nome + "</extra>",
        ))
    fig.update_layout(
        title="Variação Acumulada desde Jan/2025 (%)",
        xaxis_title="Data",
        yaxis_title="Variação (%)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
        template="plotly_white",
    )
    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)
    return fig.to_html(full_html=False)


def grafico_volume(dados):
    fig = go.Figure()
    for nome, df in dados.items():
        fig.add_trace(go.Bar(
            x=df.index,
            y=df["Volume"].squeeze(),
            name=nome,
            marker_color=CORES[nome],
            opacity=0.75,
            hovertemplate="%{y:,.0f}<extra>" + nome + "</extra>",
        ))
    fig.update_layout(
        title="Volume Diário Negociado",
        xaxis_title="Data",
        yaxis_title="Volume",
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        template="plotly_white",
    )
    return fig.to_html(full_html=False)


@app.route("/")
def index():
    dados = buscar_dados()
    return render_template(
        "index.html",
        grafico_preco=grafico_preco(dados),
        grafico_variacao=grafico_variacao(dados),
        grafico_volume=grafico_volume(dados),
    )


if __name__ == "__main__":
    app.run(debug=True)
