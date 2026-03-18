from pydantic import BaseModel, Field
from typing import List, Optional

class Salary(BaseModel):
    type: str = Field(default="", description="급여 유형")
    amount: int = Field(default=0, description="금액")

class References(BaseModel):
    ideal_candidate: List[str] = Field(default_factory=list)
    notes: List[str] = Field(default_factory=list)

class JobPosting(BaseModel):
    is_newbie_eligible: bool = Field(
        description="이 공고가 '신입' 지원을 허용하는지 여부. (단, '신입 가능'이나 '경력 무관'은 True. 하지만 '1년 이상', '3년 이상' 등 명백한 필수 경력을 요구하면 False)"
    )
    company: str
    deadline: str = Field(default="")
    link: str
    position: str
    experience: str = Field(default="신입")
    education: str = Field(default="")
    salary: Salary = Field(default_factory=lambda: Salary())
    employment_type: str = Field(default="정규직")
    work_location: str = Field(default="")
    company_description: str = Field(default="")
    requirements: List[str] = Field(default_factory=list)
    preferred_qualifications: List[str] = Field(default_factory=list)
    responsibilities: List[str] = Field(default_factory=list)
    hiring_process: List[str] = Field(default_factory=list)
    references: References = Field(default_factory=lambda: References())