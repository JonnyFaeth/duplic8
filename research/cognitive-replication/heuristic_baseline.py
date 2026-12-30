"""Profile-free, author-annotated comparison heuristic (not an independent LLM)."""
import math

FEATURES=("evidence","benefit","downside_control","feasibility","reversibility")

def probabilities(option_features):
    """Uniformly weight predeclared 0..2 features and use softmax.
    Each option receives annotations from the scenario author. The routine
    receives no participant profile or answers and has no fitted parameters.
    """
    if not isinstance(option_features,dict) or len(option_features)<2:
        raise ValueError("At least two choices required")
    scores={}
    for label,features in option_features.items():
        if set(features)!=set(FEATURES):
            raise ValueError("Exactly the documented features required")
        if not all(type(v) is int and 0<=v<=2 for v in features.values()):
            raise ValueError("Annotations must be integers from 0 to 2")
        scores[label]=sum(features.values())/len(FEATURES)
    maximum=max(scores.values())
    weights={k:math.exp(v-maximum) for k,v in scores.items()}
    total=sum(weights.values())
    return {k:v/total for k,v in weights.items()}
