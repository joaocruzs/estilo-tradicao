BACKEND
cd backend
python -m venv venv

.\venv\Scripts\Activate.ps1

python -m pip install --upgrade pip


FRONTEND
npx create-next-app@latest frontend

cd frontend
npm run dev