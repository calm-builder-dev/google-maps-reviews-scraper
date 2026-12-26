# Google Maps Reviews Scraper: Python and JavaScript examples

Get the reviews of any place on Google Maps as clean JSON or CSV: text, star rating, date, owner reply and photos. Use **place links, place IDs, or a search such as "pizza" in Brooklyn**, and filter by date, stars or keyword. No Google account or Google Maps API key needed.

These examples use the **[Google Maps Reviews Scraper on Apify](https://apify.com/calm_builder/google-maps-reviews-scraper)**. It runs in the cloud, so there is nothing to host.

![Bar chart of the 300 newest Google Maps reviews of five London museums. Five-star reviews make up 87% for the Victoria and Albert Museum and the National Gallery, 80% for the Natural History Museum, 79% for the British Museum and 73% for Tate Modern](star-ratings-chart.png)

*Made from one run with five places.*

**[Try it in your browser](https://apify.com/calm_builder/google-maps-reviews-scraper)** · [Python](#python) · [JavaScript](#javascript) · [Sample output](#sample-output) · [FAQ](#faq)

## What people use it for

- **Competitor research:** compare what customers say about you and the places nearby
- **Complaint tracking:** collect only the 1 and 2 star reviews and see which ones got a reply
- **Review monitoring:** run on a schedule and get only the latest reviews
- **Text analysis:** feed reviews to a sentiment model or an AI assistant

## Quick start

1. Create a free [Apify account](https://console.apify.com/sign-up).
2. Copy your API token from [Settings → API & Integrations](https://console.apify.com/settings/integrations).
3. Save it as an environment variable named `APIFY_TOKEN`.

Prefer not to code? Open the [Actor page](https://apify.com/calm_builder/google-maps-reviews-scraper), paste a Google Maps link and press Start.

### Python

```bash
pip install "apify-client>=3"
```

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("calm_builder/google-maps-reviews-scraper").call(
    run_input={
        "searchStringsArray": ["pizza"],
        "locationQuery": "Brooklyn, New York",
        "maxCrawledPlacesPerSearch": 3,
        "maxReviews": 10,
    }
)

for review in client.dataset(run.default_dataset_id).iterate_items():
    print(review.get("stars"), review["placeTitle"], review.get("text"))
```

### JavaScript

```bash
npm install apify-client
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('calm_builder/google-maps-reviews-scraper').call({
    searchStringsArray: ['pizza'],
    locationQuery: 'Brooklyn, New York',
    maxCrawledPlacesPerSearch: 3,
    maxReviews: 10,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const x of items) console.log(x.stars, x.placeTitle, x.text);
```

## Ready-made examples

| File | What it does |
|---|---|
| [compare_places.py](examples/compare_places.py) | Compares the average rating and share of low ratings in the latest reviews of different places |
| [compare_places.mjs](examples/compare_places.mjs) | The same in JavaScript |
| [recent_complaints.py](examples/recent_complaints.py) | Prints the 1 and 2 star reviews of the last 30 days and whether the owner replied |

Output of `python compare_places.py` on 26 December 2026:

```text
The British Museum: 100 latest reviews, average 4.66, 3% with 1 or 2 stars
Tate Modern: 100 latest reviews, average 4.62, 4% with 1 or 2 stars
```

## Get only the reviews you need

All 1 and 2 star reviews of 2026 that mention a queue:

```json
{
  "startUrls": [{ "url": "https://www.google.com/maps/place/?q=place_id:ChIJB9OTMDIbdkgRp0JWbQGZsS8" }],
  "reviewsStars": ["1", "2"],
  "reviewsStartDate": "2026-01-01",
  "reviewsFilterString": "queue",
  "maxReviews": 100000
}
```

## Sample output

One row per review. A restaurant review, shortened:

```json
{
  "status": "found",
  "placeTitle": "Razza",
  "placeCategory": "Pizza restaurant",
  "placeCity": "Jersey City",
  "stars": 5,
  "text": "Amazing food, great service, and a really cool atmosphere. [...]",
  "originalLanguage": "en",
  "reviewDetailedRating": { "Food": 5, "Service": 5, "Atmosphere": 5 },
  "reviewContext": { "Order type": "Dine in", "Reservation": "Reservations recommended" }
}
```

Real files to look at: [museum-reviews.csv](sample-output/museum-reviews.csv) has 34 short reviews picked from the run behind the chart, with the main columns. [review.json](sample-output/review.json) shows the main fields of one review. Reviewer names, profile links, review links and photos are removed from these samples to protect the reviewers.

Each run also gives you a Places table with the address, phone, website, rating and star breakdown of every place.

## Main inputs

| Input | What it does |
|---|---|
| `startUrls` | Google Maps links of the places |
| `placeIds` | Google place IDs, if you have them |
| `searchStringsArray`, `locationQuery` | Finds places by search: what, and where |
| `maxCrawledPlacesPerSearch` | Limit of places for each search |
| `maxReviews` | Limit of reviews for each place |
| `reviewsSort` | `newest`, `mostRelevant`, `highestRanking` or `lowestRanking` |
| `reviewsStartDate`, `reviewsEndDate` | A date such as `2026-01-31`, or a period such as `30 days` |
| `reviewsStars` | Keeps only these star ratings |
| `reviewsFilterString` | Keeps only reviews with this word or phrase |
| `scrapeReviewsPersonalData` | Set to `false` to leave out the reviewer's name, photo and profile link |
| `language` | The language reviews are translated into. The original text is kept too |

See [all inputs](https://apify.com/calm_builder/google-maps-reviews-scraper/input-schema) on the Actor page.

## FAQ

**Do I need a Google account or a Google Maps API key?**
No. You only need an Apify account.

**Can I get every review of a place?**
Set `maxReviews` to a high number such as `100000` and keep the default `newest` order.

**Should I use a link or a search?**
If you know the place, use its link: open it on Google Maps and copy the address bar. Use a search to collect reviews of many places of one kind, such as dentists in Austin.

**How do I get only new reviews?**
Set `reviewsStartDate` to `1 day` or `7 days`, save the input as a task on Apify and add a [schedule](https://docs.apify.com/platform/schedules). Send the results to Slack, email or a sheet through Apify's [integrations](https://docs.apify.com/platform/integrations).

**Why do some reviews have no text?**
Many people leave only a star rating. Those rows still have the stars and the date.

**What if no review matches my filters?**
You get one row for that place with `status` set to `no_matching_reviews`. Review rows have `status` set to `found`.

**Can I leave out personal data?**
Yes. Set `scrapeReviewsPersonalData` to `false`, as the example files here do. The review text stays as it was written, so it can still mention people.

**Can I use it with n8n, Make, Zapier or an AI assistant?**
Yes, through Apify's [integrations](https://docs.apify.com/platform/integrations) and [MCP server](https://docs.apify.com/platform/integrations/mcp).

**What does it cost?**
You pay for each review saved, plus small fees for each place checked and for starting a run. Current prices are on the [Actor page](https://apify.com/calm_builder/google-maps-reviews-scraper/pricing).

## Help

Problem with the data or a missing field? [Open an issue on Apify](https://apify.com/calm_builder/google-maps-reviews-scraper/issues/open). More tools: [Calm Builder on Apify](https://apify.com/calm_builder).

<sub>The example code is under the [MIT license](LICENSE). This project is independent and not affiliated with or endorsed by Google. Reviews can contain personal data, so please follow the privacy laws and terms that apply to your use.</sub>
