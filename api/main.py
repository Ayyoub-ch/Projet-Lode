from fastapi import FastAPI
import logging
import time
import os


# Séries temporelles
from routers.time_series.time_series_by_interval import router as time_series_interval_router
from routers.time_series.time_series_by_type import router as time_series_type_router

# Prix
from routers.prices.prices_by_type import router as prices_by_type_router


start = time.time()
logger = logging.getLogger(__name__)

app = FastAPI()

app.include_router(time_series_interval_router)
app.include_router(time_series_type_router)

app.include_router(prices_by_type_router)


@app.get("/")
async def read_root():
    return {"message": "API Lode opérationnel"} 

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Lode API...")
    logger.info(f"Startup time: {time.time() - start} seconds")
    
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down Lode API...")
    
    
if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)