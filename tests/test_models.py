import pytest
from src.models.candidate import Candidate
from src.models.job_requirements import JobRequirements
from src.models.report import MatchReport

def test_candidate_creation():
    cand = Candidate(
        id="c1",
        name="Alice",
        email="alice@test.com",
        resume_text="Hello world",
        years_experience=5.0
    )
    assert cand.id == "c1"
    assert cand.name == "Alice"
    assert cand.parsed_skills == []

def test_job_requirements_validation():
    job = JobRequirements(
        id="j1",
        title="Software Engineer",
        description="Write code",
        must_have_skills=["Python", "Git"],
        required_experience_years=3
    )
    assert job.id == "j1"
    
    # test validation
    res = job.validate_candidate_requirements(years_exp=4, candidate_skills=["Python", "Git", "Docker"])
    assert res["must_have_skills"] is True
    assert res["experience_level"] is True
    assert res["overall_match"] is True
    
    res_fail = job.validate_candidate_requirements(years_exp=2, candidate_skills=["Python"])
    assert res_fail["must_have_skills"] is False
    assert res_fail["experience_level"] is False
    assert res_fail["overall_match"] is False

def test_match_report_creation():
    report = MatchReport(
        id="r1",
        candidate_id="c1",
        job_id="j1",
        overall_match_score=80.0,
        match_percentage=80.0,
        recommendation="Hire",
        reasoning="Good fit"
    )
    assert report.candidate_id == "c1"
    assert report.recommendation == "Hire"
