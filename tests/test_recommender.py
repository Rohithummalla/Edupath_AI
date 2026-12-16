import pandas as pd
from src.recommender import recommend_courses

def test_scores_are_sorted_and_valid():
    df = pd.read_csv("data/courses.csv")
    profile = {"education_level":"After Intermediate","stream":"MPC","marks":85,"interests":["Technology"],"budget":150000,"state":"Telangana"}
    result = recommend_courses(profile,df)
    assert not result.empty
    assert result.score.is_monotonic_decreasing
    assert result.score.between(0,100).all()

def test_after_10th_filter():
    df = pd.read_csv("data/courses.csv")
    p = {"education_level":"After 10th","stream":"Any","marks":70,"interests":[],"budget":50000,"state":"Either"}
    result = recommend_courses(p,df)
    assert set(result.education_level) == {"After 10th"}
