from sklearn.tree import DecisionTreeClassifier
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE

def get_pipeline():
    return Pipeline([
        ('smote', SMOTE(random_state=42)),
        ('model', DecisionTreeClassifier(
            max_depth=3,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42
        ))
    ])