def score_axis(answers, axis_questions):
    """
    answers: list of ints 1–5 from the user, same order as axis_questions
    axis_questions: list of dicts from questions[axis]
    returns: int total for that axis
    """
    total = 0
    for ans, q in zip(answers, axis_questions):
        if q["reverse"]:
            # reverse 1–5 -> 5–1
            ans = 6 - ans
        total += ans
    return total


def classify_axis(total):
    """
    With 5 questions, min=5, max=25
    tweak thresholds if you want tighter mids
    """
    if total <= 12:
        return "low"
    elif total <= 17:
        return "mid"
    else:
        return "high"


def build_code(axis_levels):
    """
    axis_levels: dict like
    {
        "drive": "high",
        "reward_sensitivity": "high",
        "stress_regulation": "low",
        "adaptability": "high"
    }
    returns: string like "D+R+S-A+"
    """
    d = (
        "D+"
        if axis_levels["drive"] == "high"
        else "D-" if axis_levels["drive"] == "low" else "D~"
    )
    r = (
        "R+"
        if axis_levels["reward_sensitivity"] == "high"
        else "R-" if axis_levels["reward_sensitivity"] == "low" else "R~"
    )
    s = (
        "S+"
        if axis_levels["stress_regulation"] == "high"
        else "S-" if axis_levels["stress_regulation"] == "low" else "S~"
    )
    a = (
        "A+"
        if axis_levels["adaptability"] == "high"
        else "A-" if axis_levels["adaptability"] == "low" else "A~"
    )
    return f"{d}{r}{s}{a}"
