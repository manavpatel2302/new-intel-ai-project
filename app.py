import streamlit as st
import trimesh
from io import BytesIO
import analysis
import visualization
import pandas as pd

def display_metadata(mesh):
    st.header("Model Metadata")
    st.write(f"**Volume:** {mesh.volume:.2f} cubic units")
    st.write(f"**Surface Area:** {mesh.area:.2f} square units")
    st.write(f"**Bounding Box:** {mesh.bounds}")
    st.write(f"**Is watertight?** {mesh.is_watertight}")

def display_analysis(mesh):
    st.header("Analysis & Optimization")
    scores = analysis.calculate_scores(mesh)

    # Display radar chart
    radar_fig = visualization.create_radar_chart(scores)
    st.plotly_chart(radar_fig)

    # Display scores as text as well
    for score_name, score_value in scores.items():
        st.write(f"**{score_name}:** {score_value:.2f}")

    return scores

def display_report_download(scores):
    st.header("Download Report")
    report_df = pd.DataFrame([scores])
    csv = report_df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Download Report as CSV",
        data=csv,
        file_name='optimization_report.csv',
        mime='text/csv',
    )

def main():
    st.title("Cost-Effective Custom AI Framework for R&D")
    st.sidebar.title("Options")

    uploaded_file = st.sidebar.file_uploader("Upload a 3D model (STL, OBJ, PLY)", type=["stl", "obj", "ply"])
    use_sample_data = st.sidebar.button("Use Sample Data")

    mesh = None

    if uploaded_file is not None:
        try:
            st.write("Loading uploaded file...")
            file_bytes = uploaded_file.read()
            file_ext = uploaded_file.name.split('.')[-1]
            mesh = trimesh.load(BytesIO(file_bytes), file_type=file_ext)
            st.success("File loaded successfully.")
        except Exception as e:
            st.error(f"Error loading file: {e}")
            mesh = None

    elif use_sample_data:
        st.write("Loading sample data...")
        mesh = trimesh.primitives.Box(extents=[10, 10, 10])
        st.write("Sample data loaded.")

    else:
        st.info("Please upload a file or use the sample data.")

    if mesh is not None:
        try:
            st.header("3D Model Preview")
            fig = visualization.mesh_to_fig(mesh)
            st.plotly_chart(fig)

            display_metadata(mesh)
            scores = display_analysis(mesh)
            display_report_download(scores)
        except Exception as e:
            st.error(f"An error occurred during analysis or visualization: {e}")

if __name__ == "__main__":
    main()
