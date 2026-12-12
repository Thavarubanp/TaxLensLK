from fastapi import FastAPI

app = FastAPI(
    title="TaxLensLK AI Service",
    description="AI-powered Sri Lankan tax assistant",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to TaxLensLK AI Service"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}