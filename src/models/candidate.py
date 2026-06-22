"""Candidate data model for the matching agent."""
from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel, Field


class Candidate(BaseModel):
    """Represents a job candidate with their resume information and agent-generated scores."""
    
    # Basic Information
    id: str = Field(..., description="Unique identifier for the candidate")
    name: str = Field(..., description="Candidate's full name")
    email: str = Field(..., description="Candidate's email address")
    phone: Optional[str] = Field(None, description="Candidate's phone number")
    
    # Resume Information
    resume_text: str = Field(..., description="Full resume text content")
    
    # Parsed Resume Data
    parsed_skills: List[str] = Field(default_factory=list, description="List of extracted skills")
    years_experience: int = Field(default=0, description="Total years of professional experience")
    current_role: str = Field(default="", description="Current or most recent job title")
    education: List[str] = Field(default_factory=list, description="Educational qualifications")
    location: str = Field(default="", description="Current location/city")
    availability: str = Field(default="", description="Availability status (e.g., 'immediate', '2 weeks')")
    
    # Agent-Generated Scores and Rankings
    overall_score: float = Field(default=0.0, description="Overall match score (0-100)")
    skill_scores: Dict[str, float] = Field(
        default_factory=dict, 
        description="Individual skill match scores"
    )
    ranking_position: int = Field(default=-1, description="Position in the ranking (-1 if not ranked)")
    matched_requirements: List[str] = Field(
        default_factory=list, 
        description="List of matched job requirements"
    )
    gap_analysis: Dict = Field(
        default_factory=dict, 
        description="Analysis of missing skills/experience"
    )
    reasoning: str = Field(default="", description="Explanation of the ranking decision")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now, description="Candidate creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")

    class Config:
        """Pydantic configuration."""
        json_schema_extra = {
            "example": {
                "id": "cand_001",
                "name": "John Doe",
                "email": "john.doe@example.com",
                "phone": "+1-555-0123",
                "resume_text": "John Doe is a software engineer with...",
                "parsed_skills": ["Python", "JavaScript", "React"],
                "years_experience": 5,
                "current_role": "Senior Software Engineer",
                "education": ["BS Computer Science"],
                "location": "San Francisco, CA",
                "availability": "2 weeks",
                "overall_score": 85.5,
                "ranking_position": 1,
            }
        }

    def __str__(self) -> str:
        """String representation of candidate."""
        return f"{self.name} ({self.current_role}) - Score: {self.overall_score}"

    def to_summary(self) -> str:
        """Generate a brief summary of the candidate."""
        return (
            f"**{self.name}** - {self.current_role}\n"
            f"Experience: {self.years_experience} years | "
            f"Skills: {', '.join(self.parsed_skills[:5])}\n"
            f"Location: {self.location} | Availability: {self.availability}\n"
            f"Overall Match: {self.overall_score}%"
        )
