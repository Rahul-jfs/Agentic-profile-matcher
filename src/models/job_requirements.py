"""Job requirements data model for the matching agent."""
from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel, Field


class JobRequirements(BaseModel):
    """Represents a job description and extracted requirements."""
    
    # Job Information
    id: str = Field(..., description="Unique identifier for the job")
    title: str = Field(..., description="Job title")
    description: str = Field(..., description="Full job description")
    company: str = Field(default="", description="Company name")
    
    # Extracted Requirements
    must_have_skills: List[str] = Field(
        default_factory=list, 
        description="Non-negotiable skills required"
    )
    nice_to_have_skills: List[str] = Field(
        default_factory=list, 
        description="Desired but not required skills"
    )
    required_experience_years: int = Field(
        default=0, 
        description="Minimum years of experience required"
    )
    preferred_education: List[str] = Field(
        default_factory=list, 
        description="Preferred educational qualifications"
    )
    
    # Location and Flexibility
    location: str = Field(default="", description="Job location")
    remote_friendly: bool = Field(default=False, description="Whether the job is remote-friendly")
    relocation_assistance: bool = Field(default=False, description="Whether relocation assistance is provided")
    
    # Compensation
    salary_range: Dict[str, float] = Field(
        default_factory=dict, 
        description="Salary range {'min': value, 'max': value}"
    )
    
    # Additional Details
    job_type: str = Field(default="Full-time", description="Job type (Full-time, Part-time, Contract, etc.)")
    level: str = Field(default="Mid-level", description="Experience level (Junior, Mid-level, Senior, Lead)")
    department: str = Field(default="", description="Department or team")
    reporting_to: str = Field(default="", description="Reporting structure")
    
    # Metadata
    created_at: datetime = Field(default_factory=datetime.now, description="Job creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")

    class Config:
        """Pydantic configuration."""
        json_schema_extra = {
            "example": {
                "id": "job_001",
                "title": "Senior Python Developer",
                "description": "We are looking for a Senior Python Developer...",
                "company": "Tech Company Inc",
                "must_have_skills": ["Python", "Django", "PostgreSQL"],
                "nice_to_have_skills": ["Kubernetes", "AWS"],
                "required_experience_years": 5,
                "preferred_education": ["BS Computer Science"],
                "location": "San Francisco, CA",
                "remote_friendly": True,
                "relocation_assistance": False,
                "salary_range": {"min": 120000, "max": 180000},
                "job_type": "Full-time",
                "level": "Senior",
            }
        }

    def __str__(self) -> str:
        """String representation of job requirements."""
        return f"{self.title} at {self.company} ({self.location})"

    def to_summary(self) -> str:
        """Generate a brief summary of the job requirements."""
        return (
            f"**{self.title}** - {self.company}\n"
            f"Location: {self.location} | "
            f"Remote: {'Yes' if self.remote_friendly else 'No'}\n"
            f"Must-Have Skills: {', '.join(self.must_have_skills)}\n"
            f"Required Experience: {self.required_experience_years} years\n"
            f"Salary: ${self.salary_range.get('min', 0):,.0f} - ${self.salary_range.get('max', 0):,.0f}"
        )

    def get_total_skills_required(self) -> List[str]:
        """Get all required skills (must-have + nice-to-have)."""
        return self.must_have_skills + self.nice_to_have_skills

    def validate_candidate_requirements(self, years_exp: int, candidate_skills: List[str]) -> Dict[str, bool]:
        """
        Validate if a candidate meets the basic requirements.
        
        Args:
            years_exp: Candidate's years of experience
            candidate_skills: List of candidate's skills
            
        Returns:
            Dictionary with validation results
        """
        must_have_present = all(
            skill in candidate_skills for skill in self.must_have_skills
        )
        experience_met = years_exp >= self.required_experience_years
        
        return {
            "must_have_skills": must_have_present,
            "experience_level": experience_met,
            "overall_match": must_have_present and experience_met,
        }
