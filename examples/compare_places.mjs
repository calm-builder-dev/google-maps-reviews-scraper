// Compare the latest Google Maps reviews of different places.
//
// npm install apify-client
// Set the APIFY_TOKEN environment variable, then:
// node compare_places.mjs "GOOGLE_MAPS_LINK_1" "GOOGLE_MAPS_LINK_2"
//
// To get a link, open the place on Google Maps and copy the address bar.
import { ApifyClient } from 'apify-client';

const args = process.argv.slice(2);
const links = args.length ? args : [
    'https://www.google.com/maps/place/?q=place_id:ChIJB9OTMDIbdkgRp0JWbQGZsS8', // British Museum
    'https://www.google.com/maps/place/?q=place_id:ChIJlRl2MakEdkgR55tr4CNv_B8', // Tate Modern
];
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('calm_builder/google-maps-reviews-scraper').call({
    startUrls: links.map((url) => ({ url })),
    maxReviews: 100,
    scrapeReviewsPersonalData: false, // leaves out who wrote the review
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();

const stars = {};
for (const row of items) {
    if (row.status === 'found') (stars[row.placeTitle] ??= []).push(row.stars);
}

for (const [place, s] of Object.entries(stars)) {
    const average = s.reduce((a, b) => a + b, 0) / s.length;
    const low = (100 * s.filter((x) => x <= 2).length) / s.length;
    console.log(`${place}: ${s.length} latest reviews, average ${average.toFixed(2)}, ${low.toFixed(0)}% with 1 or 2 stars`);
}
