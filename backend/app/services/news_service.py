from ml.news_model.predict import predict_news
from .search_service import verify_on_web

def check_news(text: str):
    # 1. Get model prediction
    result = predict_news(text)
    
    # 2. Live Web Verification
    trusted_sources = verify_on_web(text)
    result["sources"] = trusted_sources
    
    # 3. Hybrid Logic: If trusted sources are found, it's very likely Real
    # regardless of what the old 2017 model says.
    if trusted_sources:
        # Boost confidence if model disagreed
        if result["prediction"] == "Fake":
            result["prediction"] = "Real"
            result["confidence"] = 0.95 # High confidence because live search verified it
            result["explanation"].append("Verified against live news sources (BBC/Reuters/AP).")
        else:
            # If both agree, even better
            result["confidence"] = max(result.get("confidence", 0), 0.98)
            
    return result
