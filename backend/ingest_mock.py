"""
Mock version of ingest.py for testing without real OpenAI API key.
Creates sample documents and ChromaDB structure for demo purposes.
"""
import os
import re
import json
from pathlib import Path
from typing import List, Dict, Any


def extract_policy_area(filename: str) -> str:
    """Extract policy area from filename."""
    filename_upper = filename.upper()
    
    if filename.startswith("UC_"):
        return "UC-internal"
    elif "FERPA" in filename_upper:
        return "FERPA"
    elif "HIPAA" in filename_upper:
        return "HIPAA"
    elif "NIH" in filename_upper or "NSF" in filename_upper:
        return "federal-research"
    else:
        return "general"


def extract_section_headers(text: str) -> str:
    """Extract section headers from text."""
    lines = text.split("\n")
    headers = []
    
    for line in lines[:20]:  # Look at first 20 lines
        stripped = line.strip()
        # Check for lines in ALL CAPS or "Section X" pattern
        if stripped and (stripped.isupper() or re.match(r"^Section\s+\d+", stripped)):
            headers.append(stripped)
            if len(headers) >= 2:
                break
    
    return headers[0] if headers else "General"


def create_sample_docs(docs_dir: str) -> None:
    """Create sample policy documents if directory is empty."""
    if os.listdir(docs_dir):
        return
    
    uc_ai_policy = """UC AI ACCEPTABLE USE POLICY

OVERVIEW
The University of Cincinnati is committed to responsible AI adoption. This policy outlines acceptable uses of AI tools like BearcatGPT in teaching, research, and administrative functions.

PERMITTED USES
- Using BearcatGPT to brainstorm ideas, outline research papers, or draft administrative documents
- Analyzing de-identified or public domain data with AI tools
- Generating conceptual frameworks or summaries for learning purposes
- Using AI to improve accessibility of course materials

PROHIBITED USES
- Submitting AI-generated work as your own without attribution
- Using AI to analyze sensitive student data without proper de-identification
- Using university resources to train external AI models
- Using AI tools to create unauthorized copies of copyrighted academic materials

STUDENT DATA GUIDELINES
Students must not submit personally identifiable information to external AI tools unless explicitly de-identified. All student work containing feedback must be kept confidential and not shared with AI systems without explicit consent.

RESEARCH CONSIDERATIONS
Faculty should document AI tool usage in research methodology sections. Consult your IRB before using AI in human subjects research. Ensure compliance with data privacy regulations when using AI.

For questions, contact the Office of Information Technology."""

    ferpa_summary = """FERPA: KEY PROVISIONS FOR AI COMPLIANCE

WHAT IS FERPA?
The Family Educational Rights and Privacy Act (FERPA) protects the privacy of student education records maintained by schools that receive federal funding.

BASIC RIGHTS
- Students have the right to inspect and review their educational records
- Students can request amendments to inaccurate records
- Schools must obtain written consent before disclosing personally identifiable information from education records

DE-IDENTIFICATION STANDARDS
Data is considered de-identified under FERPA when:
- Student name, ID number, or other direct identifiers are removed
- Any combination of characteristics that would allow identification is removed
- The data processor agrees not to identify students

THIRD-PARTY TOOL CONSIDERATIONS
Before using AI tools with educational data:
1. Verify the tool's data handling practices
2. Ensure student data is de-identified
3. Obtain appropriate institutional approval
4. Document your data sharing practices

VIOLATIONS AND PENALTIES
FERPA violations can result in loss of federal funding, legal liability, and institutional sanctions. Always err on the side of caution with student data."""

    hipaa_deidentification = """HIPAA DE-IDENTIFICATION GUIDANCE

HIPAA OVERVIEW
The Health Insurance Portability and Accountability Act (HIPAA) protects personal health information (PHI) in healthcare settings. Researchers and healthcare providers must understand de-identification requirements.

WHAT DATA NEEDS PROTECTION?
Any health information that can be linked to an individual is PHI, including:
- Medical records and diagnostic information
- Billing and claims data
- Dates of service and appointments
- Any identifier (name, MRN, phone, email, social security number)

DE-IDENTIFICATION METHODS
Safe Harbor Method: Remove all of the following identifiers:
- Names, addresses, phone numbers, fax numbers, email addresses
- Medical record numbers, health insurance numbers, account numbers
- Birth dates, admission/discharge dates (keep only year)
- Genetic information
- Any unique identifying numbers or codes

Expert Determination: A qualified expert can assess whether re-identification risk is minimal

RESEARCH AND AI TOOLS
De-identified data CAN generally be used without HIPAA restrictions, but ensure:
- De-identification is performed correctly using Safe Harbor or Expert Determination
- No re-identification attempts are made
- Data processors sign Business Associate Agreements when required
- Your IRB has reviewed the research protocol

PENALTIES FOR VIOLATIONS
Willful HIPAA violations can result in fines up to $50,000 per violation, plus civil and criminal liability."""

    os.makedirs(docs_dir, exist_ok=True)
    
    with open(os.path.join(docs_dir, "UC_AI_Acceptable_Use_Policy.txt"), "w") as f:
        f.write(uc_ai_policy)
    
    with open(os.path.join(docs_dir, "FERPA_Key_Provisions.txt"), "w") as f:
        f.write(ferpa_summary)
    
    with open(os.path.join(docs_dir, "HIPAA_DeIdentification_Guidance.txt"), "w") as f:
        f.write(hipaa_deidentification)
    
    print("✓ Created 3 sample policy documents in ./docs")


def ingest_documents_mock(docs_dir: str = "./docs") -> None:
    """
    Mock ingestion that creates documents locally without requiring valid API keys.
    Useful for testing the UI structure.
    """
    # Create sample docs if empty
    os.makedirs(docs_dir, exist_ok=True)
    create_sample_docs(docs_dir)
    
    print("Ingesting policy documents (mock mode)...")
    
    # Get all PDF and TXT files
    docs_path = Path(docs_dir)
    files = list(docs_path.glob("*.pdf")) + list(docs_path.glob("*.txt"))
    
    if not files:
        print("No documents found in ./docs")
        return
    
    # Create a mock database file for demo purposes
    mock_db = {
        "collections": {
            "uc_policies": {
                "documents": []
            }
        }
    }
    
    for file_path in files:
        filename = file_path.name
        print(f"\n📄 Processing: {filename}")
        
        try:
            # Load file content
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract metadata
            policy_area = extract_policy_area(filename)
            section = extract_section_headers(content)
            
            # Split into chunks (simple split)
            chunk_size = 600
            chunks = []
            words = content.split()
            current_chunk = []
            
            for word in words:
                current_chunk.append(word)
                if len(' '.join(current_chunk)) >= chunk_size:
                    chunks.append(' '.join(current_chunk))
                    current_chunk = []
            
            if current_chunk:
                chunks.append(' '.join(current_chunk))
            
            # Add to mock database
            for i, chunk_text in enumerate(chunks):
                doc_entry = {
                    "id": f"{filename}_{i}",
                    "text": chunk_text,
                    "doc_name": filename,
                    "section": section,
                    "policy_area": policy_area,
                }
                mock_db["collections"]["uc_policies"]["documents"].append(doc_entry)
            
            print(f"  ✓ Created {len(chunks)} chunks")
            
        except Exception as e:
            print(f"  ✗ Error processing {filename}: {str(e)}")
    
    # Save mock database
    mock_db_path = os.path.join(docs_dir, "..", "mock_documents.json")
    os.makedirs(os.path.dirname(mock_db_path), exist_ok=True)
    with open(mock_db_path, 'w') as f:
        json.dump(mock_db, f, indent=2)
    
    total_chunks = len(mock_db["collections"]["uc_policies"]["documents"])
    print(f"\n✓ Mock ingestion complete! Total chunks: {total_chunks}")
    print(f"  Mock database saved to: {os.path.abspath(mock_db_path)}")
    print("\n📌 To use real embeddings with the actual API:")
    print("   1. Set a valid OPENAI_API_KEY in .env")
    print("   2. Run: python ingest.py (the real version)")


if __name__ == "__main__":
    import sys
    docs_dir = sys.argv[1] if len(sys.argv) > 1 else "./docs"
    ingest_documents_mock(docs_dir)
