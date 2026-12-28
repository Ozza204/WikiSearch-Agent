from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow the local React page to send JSON questions to this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


# Define the data Python expects to receive from React.
class ResearchRequest(BaseModel):
    query: str


# Run this function whenever someone sends a POST request to /research.
@app.post("/research")
def research(request: ResearchRequest):
    return {"answer": f"You asked about {request.query}"}
