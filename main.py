from fastapi import FastAPI, Depends, HTTPException, Request
from datacollect import fetch_market_data
from analysis import analyze_with_llm
from auth import get_current_user, rate_limit

app = FastAPI()

API_KEY = "AIzaSyCJvmsXBvIrO00O1s6v8gyLindWI5pcF_Q"  # Replace with your api key this is mine

@app.get("/analyze/{sector_name}")
async def analyze_sector(
    sector_name: str,
    user=Depends(get_current_user),
    _: None = Depends(rate_limit),
):
    try:
        market_data = await fetch_market_data(sector_name, API_KEY)
        if not market_data:
            raise HTTPException(status_code=404, detail="No market data found.")
        report = await analyze_with_llm(sector_name, market_data, API_KEY)

        # Save markdown report to project root folder
        filename = f"{sector_name}_market_report.md"
        with open(filename, "w", encoding="utf-8") as file:
            file.write(report)

        return {"message": f"Report saved to {filename}", "filename": filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


