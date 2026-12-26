"""Compare the latest Google Maps reviews of different places.

pip install "apify-client>=3"
Set the APIFY_TOKEN environment variable, then:
python compare_places.py "GOOGLE_MAPS_LINK_1" "GOOGLE_MAPS_LINK_2"

To get a link, open the place on Google Maps and copy the address bar.
"""
import os
import sys
from collections import defaultdict

from apify_client import ApifyClient

links = sys.argv[1:] or [
    "https://www.google.com/maps/place/?q=place_id:ChIJB9OTMDIbdkgRp0JWbQGZsS8",  # British Museum
    "https://www.google.com/maps/place/?q=place_id:ChIJlRl2MakEdkgR55tr4CNv_B8",  # Tate Modern
]
client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("calm_builder/google-maps-reviews-scraper").call(
    run_input={
        "startUrls": [{"url": link} for link in links],
        "maxReviews": 100,
        "scrapeReviewsPersonalData": False,  # leaves out who wrote the review
    }
)

stars = defaultdict(list)
for row in client.dataset(run.default_dataset_id).iterate_items():
    if row["status"] == "found":
        stars[row["placeTitle"]].append(row["stars"])

for place, s in stars.items():
    low = sum(x <= 2 for x in s) / len(s)
    print(f"{place}: {len(s)} latest reviews, average {sum(s) / len(s):.2f}, {low:.0%} with 1 or 2 stars")
