def map_json_to_standard(raw_json: dict) -> dict:
    """Converts raw JSON into a standardized structure for AI usage"""
    return {
        "business_name": raw_json.get("businessTitle", "") or raw_json.get("name", ""),
        "owner_name": raw_json.get("ownerName", "") or raw_json.get("owner", ""),
        "business_description": raw_json.get("description", "") or raw_json.get("about", ""),
        "services": raw_json.get("services", []) or raw_json.get("serviceCategories", []) or raw_json.get("categories", []),
        "location": raw_json.get("city", "") or raw_json.get("address", ""),
        "hours": raw_json.get("hours", "") or raw_json.get("workHours", ""),
        "reviews_summary": raw_json.get("reviews", "") or raw_json.get("reviews_summary", ""),
        "assets": raw_json.get("socialMedia", []) or raw_json.get("platforms", []),
        "has_demo_site": True
    }