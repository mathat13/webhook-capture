from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/capture")
async def capture(request: Request):
    payload = await request.json()
    print("\nRECEIVED PAYLOAD , response below\n")
    print(payload)
    print("--------------------------------------------------\n")
    return {"status": "ok"}
