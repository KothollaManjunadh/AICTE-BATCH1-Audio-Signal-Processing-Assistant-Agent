def analyze_problem(problem):

    mapping = {
        "Noise": {
            "issue": "Signal Noise",
            "cause": "Ground loops, poor shielding, power supply ripple"
        },
        "Distortion": {
            "issue": "Signal Distortion",
            "cause": "Clipping, saturation, incorrect gain"
        },
        "Grounding": {
            "issue": "Ground Loop",
            "cause": "Improper grounding"
        }
    }

    return mapping.get(problem, {
        "issue": "Unknown",
        "cause": "Further analysis required"
    })