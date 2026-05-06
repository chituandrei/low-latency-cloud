import asyncio
from fastapi import FastAPI, BackgroundTasks
import time
import httpx

app = FastAPI()

# Simulăm o bază de date în memorie (Redis simplificat)
cache = {"user_1": {"name": "Andrei", "balance": 100}}

# Funcția care simulează salvarea asincronă în Cloud-ul Central
async def sync_to_central_cloud(data):
    print(f"[ASYNC] Începe sincronizarea cu Central Cloud pentru: {data}")
    await asyncio.sleep(2) # Simulăm latența mare către centru (2 secunde)
    print(f"[ASYNC] Sincronizare reușită!")

@app.get("/process/{user_id}")
async def get_data(user_id: str, background_tasks: BackgroundTasks):
    start_time = time.perf_counter()
    
    # 1. Căutăm în Cache (Acces instantaneu - Local)
    user_data = cache.get(user_id, "Not Found")
    
    # 2. Programăm sincronizarea în fundal (nu blocăm utilizatorul)
    background_tasks.add_task(sync_to_central_cloud, {user_id: user_data})
    
    end_time = time.perf_counter()
    processing_time = (end_time - start_time) * 1000
    
    return {
        "status": "success",
        "data": user_data,
        "latency_ms": f"{processing_time:.4f}ms",
        "message": "Raspuns trimis de la Edge. Sincronizarea centrală rulează în fundal."
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)