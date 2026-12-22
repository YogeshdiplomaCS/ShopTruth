🛡️ ShopTruth AI — Enterprise E-Commerce Hallucination & Consumer Fraud Auditor

Built for AWS Winter League 2026 (AWS Build & Innovation Challenge)
ShopTruth AI is an enterprise-grade, real-time consumer protection and AI safety platform that audits online product listings, detects misleading discount math, catches physically impossible technical claims, and exposes fake certifications before buyers get scammed.

🚨 The Real-World Problem

Millions of online shoppers fall victim to deceptive e-commerce listings and AI-generated marketing hype featuring:
• Fake Discount Math: Inflated MRPs paired with false percentage-off claims that don't match the final selling price.
• Physically Impossible Specs: Exaggerated hardware claims (e.g., ultra-light pocket power banks claiming 60,000mAh capacity or 1-minute full charges).
• Fake Certifications & Predatory Warranties: Unverified claims of "NASA/ISRO/WHO certification" or impossible 50-to-100-year warranties.

💡 Our Solution & Dual-Layer Architecture

ShopTruth AI combines deterministic mathematical verification with fast LLM reasoning and AWS Generative AI:
1. Neuro-Symbolic Math Guard (Python): Extracts MRP, claimed discount %, and final price to perform deterministic mathematical audits with 100% precision.
2. Real-Time Semantic Hallucination Engine (Groq Cloud): Analyzes product descriptions in sub-second latency to classify fraud risks, highlight exact misleading spans, and generate a 100% honest Auto-Fixed listing.
3. Official AWS Cloud Cross-Verification (AWS PartyRock / Amazon Bedrock): Integrated directly with our public AWS PartyRock application so users and auditors can perform secondary cloud verification on Amazon Bedrock.
🔗 Live AWS PartyRock App (Amazon Bedrock): ShopTruth AWS Fake Product Auditor

✨ Key Features

• Consumer Trust Score (0–100): Instant risk scoring (CRITICAL RISK, MODERATE RISK, VERIFIED & SAFE).
• Automated Discount Math Calculator: Exposes hidden pricing discrepancies side-by-side.
• Before vs. After Auto-Fix: Rewrites deceptive marketing copy into transparent, compliant product descriptions.
• Analytics & Audit History Dashboard: Tracks session audits, flagged scams, and average trust scores.
• One-Click Compliance Export: Downloadable .JSON and .TXT consumer audit certificates.

🛠️ Tech Stack

• Frontend & UI: Python, Streamlit (Custom Enterprise SaaS Dashboard)
• AI Inference Engine: Groq Cloud API (openai/gpt-oss-120b / Llama-3.3-70B)
• AWS Cloud Integration: AWS PartyRock (Amazon Bedrock Flow)
• Architecture: Modular 5-file Python codebase (app.py, config.py, ai_auditor.py, aws_service.py, ui_components.py)

🚀 How to Run Locally

bash
git clone <YOUR_GITHUB_REPO_URL>
cd ShopTruth-AI
pip install -r requirements.txt
streamlit run app.py
Use code with caution.
(Add GROQ_API_KEY inside a .env file or Streamlit Secrets).
