"""Print the 1 and 2 star Google Maps reviews a place got recently.

pip install "apify-client>=3"
Set the APIFY_TOKEN environment variable, then:
python recent_complaints.py "GOOGLE_MAPS_LINK" "30 days"

To get a link, open the place on Google Maps and copy the address bar.
"""
import os
import sys

from apify_client import ApifyClient

TATE_MODERN = "https://www.google.com/maps/place/?q=place_id:ChIJlRl2MakEdkgR55tr4CNv_B8"

link = sys.argv[1] if len(sys.argv) > 1 else TATE_MODERN
period = sys.argv[2] if len(sys.argv) > 2 else "30 days"
client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("calm_builder/google-maps-reviews-scraper").call(
    run_input={
        "startUrls": [{"url": link}],
        "reviewsStars": ["1", "2"],
        "reviewsStartDate": period,  # or a date such as "2026-01-31"
        "maxReviews": 50,
        "scrapeReviewsPersonalData": False,  # leaves out who wrote the review
    }
)
rows = client.dataset(run.default_dataset_id).list_items().items
reviews = [r for r in rows if r["status"] == "found"]

print(f"{len(reviews)} review(s) with 1 or 2 stars in the last {period}")
for r in reviews:
    answered = "answered" if r.get("responseFromOwnerText") else "no reply"
    text = " ".join((r.get("text") or "(no text)").split())
    print(f"{r['publishedAtDate'][:10]}  {r['stars']} stars  {answered}  {text[:80]}")
