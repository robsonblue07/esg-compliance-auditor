import operator
from typing import List, Optional, Annotated
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

class EnvironmentalCriteria(BaseModel):
    max_carbon_emissions_mt: float = Field(..., description="Maximum acceptable carbon emissions in metric tons.")
    requires_renewable_energy_cert: bool = Field(..., description="Flag indicating if a renewable energy certificate is mandatory.")
    waste_recycling_minimum_pct: float = Field(..., ge=0.0, le=100.0, description="Minimum required percentage of recycled waste.")

class SocialCriteria(BaseModel):
    zero_child_labor_policy_verified: bool = Field(..., description="True if a strict, verifiable zero child labor policy is explicitly found.")
    minimum_wage_compliance: bool = Field(..., description="True if evidence shows compliance with local minimum wage laws.")
    diversity_inclusion_score_min: float = Field(..., ge=0.0, le=10.0, description="Minimum acceptable Diversity & Inclusion index score out of 10.")

class GovernanceCriteria(BaseModel):
    has_independent_board: bool = Field(..., description="Requires an independent board of directors.")
    anti_corruption_policy_active: bool = Field(..., description="Requires an active, audited anti-corruption/anti-bribery policy.")

class ESGAuditFramework(BaseModel):
    framework_name: str = Field(..., description="Name of the applied ESG framework.")
    environmental: EnvironmentalCriteria
    social: SocialCriteria
    governance: GovernanceCriteria

class AuditState(TypedDict):
    document_id: str
    document_text: str
    audit_framework: ESGAuditFramework
    extracted_metrics: dict
    compliance_score: float
    risk_level: str  
    non_compliant_flags: Annotated[List[str], operator.add]
    requires_human_review: bool
    human_feedback: Optional[str]