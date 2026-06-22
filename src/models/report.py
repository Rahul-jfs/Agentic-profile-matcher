"""Match report data model for the matching agent."""
from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel, Field


class MatchReport(BaseModel):
    """Represents a detailed match report between a candidate and a job."""
    
    # Identifiers
    id: str = Field(..., description="Unique identifier for the report")
    candidate_id: str = Field(..., description="ID of the matched candidate")
    job_id: str = Field(..., description="ID of the job")
    
    # Overall Match Information
    overall_match_score: float = Field(
        ..., 
        ge=0.0, 
        le=100.0, 
        description="Overall match score (0-100)"
    )
    match_percentage: float = Field(
        ..., 
        ge=0.0, 
        le=100.0, 
        description="Match percentage"
    )
    
    # Detailed Analysis
    skill_analysis: Dict = Field(
        default_factory=dict,
        description="Detailed skill-by-skill analysis"
    )
    experience_analysis: Dict = Field(
        default_factory=dict,
        description="Analysis of experience match"
    )
    education_analysis: Dict = Field(
        default_factory=dict,
        description="Analysis of education requirements"
    )
    
    # Recommendation
    recommendation: str = Field(
        ..., 
        description="Recommendation status: 'Hire', 'Further Review', or 'Pass'"
    )
    reasoning: str = Field(..., description="Detailed reasoning for the recommendation")
    
    # Interview Preparation
    interview_questions: List[str] = Field(
        default_factory=list,
        description="Tailored interview questions for the candidate"
    )
    interview_focus_areas: List[str] = Field(
        default_factory=list,
        description="Areas to focus on during interviews"
    )
    
    # Improvement Suggestions
    improvement_suggestions: List[str] = Field(
        default_factory=list,
        description="Suggestions for improvement if candidate is borderline"
    )
    
    # Gap Analysis
    skill_gaps: List[str] = Field(
        default_factory=list,
        description="Missing skills"
    )
    experience_gaps: List[str] = Field(
        default_factory=list,
        description="Experience gaps"
    )
    
    # Strengths
    key_strengths: List[str] = Field(
        default_factory=list,
        description="Key strengths of the candidate for this role"
    )
    unique_qualifications: List[str] = Field(
        default_factory=list,
        description="Unique qualifications beyond requirements"
    )
    
    # Risk Factors
    risk_factors: List[str] = Field(
        default_factory=list,
        description="Potential concerns or red flags"
    )
    
    # Metadata
    screening_round: int = Field(default=1, description="Which screening round this is for")
    created_at: datetime = Field(default_factory=datetime.now, description="Report creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")
    generated_by: str = Field(default="agent", description="System/user that generated this report")

    class Config:
        """Pydantic configuration."""
        json_schema_extra = {
            "example": {
                "id": "report_001",
                "candidate_id": "cand_001",
                "job_id": "job_001",
                "overall_match_score": 85.5,
                "match_percentage": 85.5,
                "recommendation": "Hire",
                "reasoning": "Strong match with all must-have skills and 5+ years of relevant experience.",
                "interview_questions": ["Tell us about your experience with..."],
                "improvement_suggestions": [],
                "skill_gaps": [],
                "key_strengths": ["Python expert", "Strong Django experience"],
            }
        }

    def __str__(self) -> str:
        """String representation of match report."""
        return f"Report {self.id}: {self.recommendation} ({self.overall_match_score}%)"

    def to_summary(self) -> str:
        """Generate a brief summary of the match report."""
        summary = (
            f"**Match Report** - Round {self.screening_round}\n"
            f"Overall Score: {self.overall_match_score}% | "
            f"Recommendation: {self.recommendation}\n\n"
            f"**Key Strengths:**\n"
        )
        for strength in self.key_strengths:
            summary += f"- {strength}\n"
        
        if self.skill_gaps:
            summary += f"\n**Skill Gaps:**\n"
            for gap in self.skill_gaps:
                summary += f"- {gap}\n"
        
        summary += f"\n**Reasoning:** {self.reasoning}\n"
        
        return summary

    def get_detailed_report(self) -> str:
        """Generate a detailed match report."""
        report = f"# Match Report - {self.recommendation}\n\n"
        report += f"**Overall Score:** {self.overall_match_score}%\n"
        report += f"**Match Percentage:** {self.match_percentage}%\n"
        report += f"**Screening Round:** {self.screening_round}\n\n"
        
        report += "## Summary\n"
        report += f"{self.reasoning}\n\n"
        
        report += "## Strengths\n"
        for strength in self.key_strengths:
            report += f"- {strength}\n"
        
        report += "\n## Skill Gaps\n"
        if self.skill_gaps:
            for gap in self.skill_gaps:
                report += f"- {gap}\n"
        else:
            report += "- No significant skill gaps\n"
        
        report += "\n## Experience Gaps\n"
        if self.experience_gaps:
            for gap in self.experience_gaps:
                report += f"- {gap}\n"
        else:
            report += "- No significant experience gaps\n"
        
        if self.risk_factors:
            report += "\n## Risk Factors\n"
            for risk in self.risk_factors:
                report += f"- {risk}\n"
        
        if self.improvement_suggestions:
            report += "\n## Improvement Suggestions\n"
            for suggestion in self.improvement_suggestions:
                report += f"- {suggestion}\n"
        
        if self.interview_focus_areas:
            report += "\n## Interview Focus Areas\n"
            for area in self.interview_focus_areas:
                report += f"- {area}\n"
        
        if self.interview_questions:
            report += "\n## Suggested Interview Questions\n"
            for i, question in enumerate(self.interview_questions, 1):
                report += f"{i}. {question}\n"
        
        return report
