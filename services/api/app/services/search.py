from app.schemas.core import SearchRequest


def normalize_search_request(payload: SearchRequest) -> dict:
    query = payload.query.strip().lower()
    intent = {
        "query": query,
        "filters": {
            "camera_ids": payload.camera_ids,
            "entity_types": payload.entity_types,
            "start_time": payload.start_time,
            "end_time": payload.end_time,
        },
    }
    if "white suv" in query:
        intent["intent"] = "vehicle_search"
        intent["vehicle_color"] = "white"
        intent["vehicle_type"] = "suv"
    elif "after 8 pm" in query:
        intent["time_hint"] = "after_8_pm"
    else:
        intent["intent"] = "generic_search"
    return intent
