def recommendations(problem):

    data = {
        "Noise": [
            "Use star grounding",
            "Add decoupling capacitors",
            "Use shielded cables"
        ],
        "Distortion": [
            "Reduce gain",
            "Check clipping",
            "Use low distortion op-amps"
        ],
        "Grounding": [
            "Use single-point ground",
            "Separate analog and power grounds"
        ]
    }

    return data.get(problem, [])

