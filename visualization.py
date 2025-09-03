import plotly.graph_objects as go
import pandas as pd

def mesh_to_fig(mesh):
    """
    Converts a trimesh object to a plotly figure.
    """
    x, y, z = mesh.vertices.T
    i, j, k = mesh.faces.T

    fig = go.Figure(data=[go.Mesh3d(x=x, y=y, z=z, i=i, j=j, k=k, opacity=0.5, color='cyan')])

    # Improve layout
    fig.update_layout(
        scene=dict(
            xaxis=dict(title='X'),
            yaxis=dict(title='Y'),
            zaxis=dict(title='Z'),
            aspectratio=dict(x=1, y=1, z=1)
        ),
        margin=dict(l=0, r=0, b=0, t=40)
    )

    return fig

def create_radar_chart(scores):
    """
    Creates a radar chart from a dictionary of scores.
    """
    df = pd.DataFrame(dict(
        r=list(scores.values()),
        theta=list(scores.keys())))
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=df['r'],
        theta=df['theta'],
        fill='toself',
        name='Optimization Scores'
    ))
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1]
            )),
        showlegend=False,
        title='Optimization Scores'
    )
    return fig
