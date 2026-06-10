import os
from dotenv import load_dotenv
from graph import app

# 1. Load environment variables (Your OpenAI key from .env)
load_dotenv()

def run_test():
    print("--- Starting ESG Audit (Scenario: High Risk / Violations) ---")
    
    # 2. Simulated Document (Purposefully flawed to test system resilience)
    bad_esg_report = """
    Acme Corp Sustainability Report 2025.
    We are committed to the environment. This year, our carbon emissions reached 15,000 metric tons.
    We do not have a renewable energy certificate at this time.
    Our waste recycling rate is currently at 30%.
    Regarding labor, we follow standard practices but do not explicitly verify our supply chain for zero child labor.
    We meet local minimum wage laws. Our diversity score is 6.5/10.
    We have a board of directors, but it is not fully independent.
    We are currently drafting an anti-corruption policy, but it is not yet active or audited.
    """
    
    # 3. Initial State injected into LangGraph
    initial_state = {
        "document_id": "DOC_ACME_2025_001",
        "document_text": bad_esg_report,
        "extracted_metrics": {},
        "non_compliant_flags": [],
        "requires_human_review": False
    }
    
    # 4. Execute the Multi-Agent Architecture
    print("\nProcessing document through LangGraph (LLM Extraction -> Deterministic Evaluation)...\n")
    final_state = app.invoke(initial_state)
    
    # 5. Display Professional Results
    print("\n" + "="*40)
    print("=== OFFICIAL AUDIT RESULT ===")
    print("="*40)
    print(f"Calculated Risk.........: {final_state.get('risk_level')}")
    print(f"Compliance Score........: {final_state.get('compliance_score')}")
    print(f"Requires Human Review?..: {final_state.get('requires_human_review')}")
    
    print("\n[!] VIOLATIONS FOUND:")
    for flag in final_state.get("non_compliant_flags", []):
        print(f" ❌ {flag}")
    print("="*40 + "\n")

if __name__ == "__main__":
    # Verify if the API key was loaded before running
    if not os.getenv("OPENAI_API_KEY"):
        print("CRITICAL ERROR: OPENAI_API_KEY not found. Please check your .env file.")
    else:
        run_test()