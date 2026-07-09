import plotly.graph_objects as go


def create_probability_chart(confidence):
    """
    Creates a horizontal confidence bar.
    """

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[confidence],
            y=["Confidence"],
            orientation="h",
            text=[f"{confidence:.2f}%"],
            textposition="inside"
        )
    )

    fig.update_layout(
        title="Prediction Confidence",
        xaxis=dict(range=[0, 100]),
        height=250,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig


def create_confidence_gauge(confidence):
    """
    Creates a gauge chart showing prediction confidence.
    """

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=confidence,
            title={"text": "Confidence"},
            gauge={
                "axis": {"range": [0, 100]}
            }
        )
    )

    fig.update_layout(height=350)

    return fig