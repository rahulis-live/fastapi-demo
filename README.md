## FastAPI + React Product App

A simple product management app with a FastAPI backend and a React frontend. It lists products, allows create/edit/delete, and includes search and sorting. The UI is branded as Rocky and uses a teal/green gradient background. The frontend does not use quantity.

### Tech Stack
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL
- **Frontend**: React (Vite-like structure with CSS modules), Axios
- **Server**: Uvicorn

### Project Structure
- `main.py`: FastAPI app and routes
- `database.py`: SQLAlchemy engine/session
- `database_models.py`: SQLAlchemy models (DB tables)
- `models.py`: Pydantic models (request/response schemas)
- `frontend/src/App.js`: Main React UI and API calls
- `frontend/src/TaglineSection.js`: Tagline subcomponent
- `frontend/src/*.css`: Styling

### Backend Setup
1. Ensure PostgreSQL is running and accessible with the connection string in `database.py`:
   - `postgresql://postgres:1234@localhost:5432/rahul`
2. Create tables automatically at startup (handled in `main.py` via `database_models.Base.metadata.create_all(bind=engine)`).
3. Install Python deps:
```bash
pip install -r requirements.txt  # or use the pyproject with: 
pip install fastapi uvicorn sqlalchemy psycopg2
```
4. Run the server:
```bash
uvicorn main:app --reload
```
- Server runs on `http://localhost:8000`

### Frontend Setup
1. From `frontend/` install deps:
```bash
npm install
```
2. Start the dev server:
```bash
npm start
```
- App runs on `http://localhost:3000`

### CORS
`main.py` allows CORS from `http://localhost:3000`.

### API Overview
Base URL: `http://localhost:8000`

- GET `/` → health check string.
- GET `/products` → list all products.
- GET `/product/{id}` → single product by id.
- POST `/products` → create product.
  - Body (Pydantic `Product`): `{ id: int, name: str, description: str, price: float }`
- PUT `/products` → update product.
  - Query param: `id` (the product id to update)
  - Body: `Product` without quantity
- DELETE `/products/{id}` → delete product.
  - Requires a JSON body (`Product`) due to the backend function signature.

Important: The backend expects PUT to `/products` with `id` as query param, and DELETE requires a JSON body. The frontend is aligned to this.

### Frontend Behavior
- Lists products with search and sorting by `id`, `name`, `price`.
- Create/edit form fields: `id`, `name`, `description`, `price`.
- Quantity has been removed across UI, logic, and payloads.
- Branding changed to “Rocky Trac” and “Powered by Rocky”.
- API client base URL: `http://localhost:8000`.

### Known Notes
- If update/delete fail, ensure:
  - PUT uses `/products` with `{ params: { id } }`.
  - DELETE sends a body `{ id, name, description, price }`. The frontend sends the existing product object.
- If you change backend routes to RESTful patterns (`PUT /products/{id}`, `DELETE /products/{id}` without body), adjust the frontend calls accordingly.
- If your DB URL/credentials differ, update `database.py`.

### Running Summary
- Start DB → run backend (`uvicorn`) → run frontend (`npm start`) → open `http://localhost:3000`.
