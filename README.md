# AI-Powered Cryptography Key Management System

## Setup

```bash
git clone <https://github.com/Kousarrrr/ckms-ai.git>
cd kms-ai
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
