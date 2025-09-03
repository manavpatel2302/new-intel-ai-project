# Cost-Effective Custom AI Framework for R&D

This is a Streamlit web application designed to help researchers and engineers rapidly prototype and optimize new component designs for cost-effectiveness, durability, and maintainability.

## Features

- **File Upload:** Upload your own 3D model files (STL, OBJ, PLY).
- **Sample Data:** Use a sample 3D model if you don't have your own file.
- **Metadata Extraction:** View basic metadata of your 3D model, such as volume, surface area, and bounding box.
- **AI-Powered Analysis:** Get scores for various optimization parameters:
  - Cost-Effectiveness
  - Material Availability
  - Durability
  - Maintainability
- **Interactive Visualization:**
  - View a 3D preview of your model.
  - See a radar chart that visualizes the trade-offs between the different optimization scores.
- **Report Generation:** Download a CSV report of the analysis.

## Tech Stack

- **Frontend:** Streamlit
- **3D Visualization:** Plotly, Trimesh
- **Data Handling:** Pandas, Numpy
- **Analysis:** Scikit-learn (for normalization), rule-based heuristics

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## How to Run

Once you have installed the dependencies, you can run the Streamlit app with the following command:

```bash
streamlit run app.py
```

The application will open in your web browser.
