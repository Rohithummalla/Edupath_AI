import pandas as pd

def recommend_courses(profile: dict, courses: pd.DataFrame) -> pd.DataFrame:
    """Explainable weighted baseline; score is not an admission probability."""
    results = []
    education = profile.get("education_level", "After 10th")
    stream = profile.get("stream", "Any")
    interests = {str(x).lower() for x in profile.get("interests", [])}
    budget = float(profile.get("budget", 0))
    marks = float(profile.get("marks", 0))
    state = profile.get("state", "Either")
    for _, row in courses.iterrows():
        if row.education_level not in (education, "Both"):
            continue
        reasons, score = [], 0.0
        threshold = float(row.suggested_min_marks)
        academic = min(1.0, marks / max(threshold, 1))
        score += 25 * academic
        reasons.append("marks match" if marks >= threshold else "marks below sample threshold; verify")
        stream_ok = stream in ("Any", "Not sure") or row.stream in ("Any", "Both", stream)
        score += 20 * stream_ok
        if stream_ok: reasons.append("stream match")
        tags = {x.strip().lower() for x in str(row.interest_tags).split("|")}
        interest_score = len(tags & interests) / max(len(interests), 1) if interests else 0.5
        score += 30 * interest_score
        if interest_score: reasons.append("interest match")
        fee_ok = float(row.estimated_fee) <= budget
        score += 15 * fee_ok
        reasons.append("within budget" if fee_ok else "above budget")
        state_ok = state == "Either" or row.state in (state, "Either")
        score += 10 * state_ok
        if state_ok: reasons.append("location match")
        item = row.to_dict()
        item["score"] = round(score, 1)
        item["explanation"] = "; ".join(reasons)
        results.append(item)
    return pd.DataFrame(results).sort_values("score", ascending=False).reset_index(drop=True) if results else pd.DataFrame()
