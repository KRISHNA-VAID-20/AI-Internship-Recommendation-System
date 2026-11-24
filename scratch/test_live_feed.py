import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from backend.app.database import init_db, get_sync_status, get_all_live_internships
from backend.app.live_feed_service import live_feed_service
from backend.app.model_engine import model_engine
from backend.app.main import (
    get_live_internships_status,
    trigger_live_sync,
    recommend,
    StudentProfile
)

init_db()

print("--- Testing Live Feed Service Sync ---")
sync_res = live_feed_service.sync()
print("Sync result:", json.dumps(sync_res, indent=2))
assert sync_res["status"] == "success"
assert sync_res["synced_vacancies"] >= 20
assert sync_res["total_available"] >= 70

combined = live_feed_service.get_combined_internships()
print(f"Total active combined internships: {len(combined)}")
assert len(combined) >= 70

live_items = get_all_live_internships()
print(f"Live items in SQLite: {len(live_items)}")
assert len(live_items) >= 20

# Test status endpoint function directly
status_data = get_live_internships_status()
print("Live status API response:", status_data)
assert status_data["total_active_internships"] >= 70
assert status_data["live_streamed_count"] >= 20

# Test manual sync endpoint function directly
res_sync = trigger_live_sync()
print("Sync API response:", res_sync["message"])

# Test recommend endpoint with live dataset
rec_data = recommend(StudentProfile(
    name="Live Candidate",
    degree="B.Tech",
    branch="CSE",
    skills=["Python", "SQL", "Docker", "Git"],
    interests=["Cloud", "DevOps"],
    preferred_location="Any",
    min_stipend=0
))
print(f"Recommendations returned: {len(rec_data['recommendations'])}")
# Verify some recommendations come from live items
live_recommended = [r for r in rec_data["recommendations"] if r.get("is_live")]
print(f"Live streamed recommendations in top results: {len(live_recommended)}")
for r in live_recommended[:3]:
    print(f"  * [ID: {r['id']}] {r['title']} @ {r['company']} (Score: {r['compatibility_score']}%)")

print("\n--- ALL LIVE FEED TESTS PASSED WITH ZERO ERRORS! ---")
