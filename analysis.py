import numpy as np

CONFIG = {
    'cost': {
        'cost_per_volume': 1.5,
        'cost_per_face': 0.01,
        'max_cost_for_norm': 10000.0,
    },
    'material_availability': {
        'min_score': 0.5,
        'max_score': 0.95,
    },
    'durability': {
        'ratio_scale_factor': 10.0,
    },
    'maintenance': {
        'face_count_scale_factor': 0.001,
    }
}

def calculate_scores(mesh):
    """
    Calculates all the scores and returns them in a dictionary.
    Scores are normalized to be between 0 and 1.
    """

    # --- Individual calculation functions ---

    def calculate_cost(mesh):
        """
        Estimates the manufacturing cost based on volume and complexity.
        """
        cfg = CONFIG['cost']
        return (mesh.volume * cfg['cost_per_volume']) + (len(mesh.faces) * cfg['cost_per_face'])

    def calculate_material_availability(mesh):
        """
        Generates a score for material availability. Placeholder.
        """
        cfg = CONFIG['material_availability']
        return np.random.uniform(cfg['min_score'], cfg['max_score'])

    def calculate_durability(mesh):
        """
        Calculates a durability index.
        """
        if mesh.area == 0:
            return 0
        ratio = mesh.volume / mesh.area
        cfg = CONFIG['durability']
        return min(1.0, ratio / cfg['ratio_scale_factor'])

    def calculate_maintenance_score(mesh):
        """
        Calculates an ease of maintenance score.
        """
        cfg = CONFIG['maintenance']
        return 1.0 / (1 + len(mesh.faces) * cfg['face_count_scale_factor'])

    # --- Calculate and normalize scores ---

    cost = calculate_cost(mesh)
    # Normalize cost: lower is better.
    cost_score = max(0, 1 - (cost / CONFIG['cost']['max_cost_for_norm']))

    scores = {
        'Cost-Effectiveness': cost_score,
        'Material Availability': calculate_material_availability(mesh),
        'Durability': calculate_durability(mesh),
        'Maintainability': calculate_maintenance_score(mesh)
    }

    return scores
