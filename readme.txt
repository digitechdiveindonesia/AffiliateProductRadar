# Affiliate Product Radar

Mini FastMoss / Shoplus Clone

## Features (Roadmap)

- [x] Connect Supabase
- [ ] Scrape Shopee Product
- [ ] Store Product
- [ ] Store Snapshots
- [ ] Keyword Search
- [ ] Trend Score
- [ ] Dashboard
- [ ] Apify Deployment

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt

playwright install chromium
```

Create `.env`

```
DATABASE_URL=...
```

Run

```bash
python main.py
```