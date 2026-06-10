import logging
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import ValidationError
from models import ESGAuditFramework, AuditState

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def extract_esg_metrics_node(state: AuditState) -> AuditState:
    logger.info(f"Starting ESG metrics extraction for document ID: {state.get('document_id')}")
    
    document_text = state.get("document_text", "")
    if not document_text:
        return {"non_compliant_flags": ["System Error: Empty document provided."]}

    llm = ChatOpenAI(model="gpt-4o", temperature=0.0)
    structured_llm = llm.with_structured_output(ESGAuditFramework)
    
    system_prompt = """
    You are an expert ESG Compliance Auditor. 
    Analyze the corporate sustainability report and extract the exact metrics required.
    Do not invent or hallucinate data. Be strictly factual.
    """
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "Document Text:\n\n{document_text}")
    ])
    
    extraction_chain = prompt | structured_llm
    
    try:
        extracted_data = extraction_chain.invoke({"document_text": document_text})
        return {"extracted_metrics": extracted_data.model_dump()}
        
    except ValidationError as e:
        logger.error(f"Pydantic Validation Error: {e}")
        return {"risk_level": "CRITICAL", "requires_human_review": True}
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return {"risk_level": "CRITICAL", "requires_human_review": True}


def evaluate_risk_node(state: AuditState) -> AuditState:
    """
    LangGraph Node: Deterministically evaluates extracted metrics against the ESG framework.
    Applies hardcoded business rules to compute compliance score and risk level.
    """
    logger.info("Starting deterministic risk evaluation...")
    
    if state.get("requires_human_review"):
        logger.warning("Human review already flagged. Skipping automated evaluation.")
        return state

    extracted = state.get("extracted_metrics", {})
    new_flags = []
    score = 100.0
    requires_review = False
    
    # 1. Environmental Validation
    env_data = extracted.get("environmental", {})
    if env_data.get("waste_recycling_minimum_pct", 0) < 50.0:
        new_flags.append("Environmental Violation: Waste recycling is below the 50% enterprise threshold.")
        score -= 30.0
        requires_review = True

    # 2. Social Validation
    social_data = extracted.get("social", {})
    if not social_data.get("zero_child_labor_policy_verified", False):
        new_flags.append("CRITICAL Social Violation: Zero child labor policy could not be verified.")
        score -= 50.0
        requires_review = True

    # 3. Governance Validation
    gov_data = extracted.get("governance", {})
    if not gov_data.get("anti_corruption_policy_active", False):
        new_flags.append("Governance Violation: Missing active anti-corruption policy.")
        score -= 20.0
        requires_review = True

    # Calculate Risk Level based on Score
    if score >= 90:
        risk_level = "LOW"
    elif score >= 70:
        risk_level = "MEDIUM"
        requires_review = True
    else:
        risk_level = "HIGH"
        requires_review = True

    logger.info(f"Evaluation completed. Score: {score} | Risk: {risk_level}")

    return {
        "compliance_score": score,
        "risk_level": risk_level,
        "non_compliant_flags": new_flags,
        "requires_human_review": requires_review
    }