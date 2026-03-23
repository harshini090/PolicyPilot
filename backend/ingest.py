"""
Document ingestion script for PolicyPilot.
Reads PDF and text files from ./docs folder and loads them into ChromaDB.
"""
import os
import re
from pathlib import Path
from typing import List, Dict, Any
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from retriever import PolicyRetriever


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


def ingest_documents(docs_dir: str = "./docs") -> None:
    """
    Load and ingest all PDF and TXT files from docs_dir into ChromaDB.
    """
    # Create sample docs if empty
    os.makedirs(docs_dir, exist_ok=True)
    create_sample_docs(docs_dir)
    
    retriever = PolicyRetriever()
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=75,
        separators=["\n\n", "\n", " ", ""]
    )
    
    print("Ingesting policy documents...")
    total_chunks = 0
    
    # Get all PDF and TXT files
    docs_path = Path(docs_dir)
    files = list(docs_path.glob("*.pdf")) + list(docs_path.glob("*.txt"))
    
    if not files:
        print("No documents found in ./docs")
        return
    
    for file_path in files:
        filename = file_path.name
        print(f"\nProcessing: {filename}")
        
        try:
            # Load document
            if file_path.suffix.lower() == ".pdf":
                loader = PyPDFLoader(str(file_path))
                docs = loader.load()
            else:  # .txt
                loader = TextLoader(str(file_path))
                docs = loader.load()
            
            if not docs:
                print(f"  ⚠ No content loaded from {filename}")
                continue
            
            # Combine all text from loaded docs
            combined_text = " ".join([doc.page_content for doc in docs])
            
            # Create a proper LangChain Document for splitting
            doc_for_split = Document(page_content=combined_text, metadata={})
            
            # Split into chunks
            chunks = text_splitter.split_documents([doc_for_split])
            
            # Extract metadata
            policy_area = extract_policy_area(filename)
            section = extract_section_headers(combined_text)
            
            # Prepare documents for ingestion
            formatted_docs = []
            for i, chunk in enumerate(chunks):
                formatted_docs.append({
                    "text": chunk.page_content,
                    "doc_name": filename,
                    "section": section,
                    "policy_area": policy_area,
                })
            
            # Add to retriever
            retriever.add_documents(formatted_docs)
            
            print(f"  ✓ Ingested {len(formatted_docs)} chunks")
            total_chunks += len(formatted_docs)
            
        except Exception as e:
            print(f"  ✗ Error processing {filename}: {str(e)}")
    
    print(f"\n✓ Ingestion complete! Total chunks: {total_chunks}")


if __name__ == "__main__":
    import sys
    docs_dir = sys.argv[1] if len(sys.argv) > 1 else "./docs"
    ingest_documents(docs_dir)
