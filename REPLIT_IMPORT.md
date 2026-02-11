# Import to Replit - Quick Start

## Step 1: Import from GitHub

1. Go to [Replit](https://replit.com)
2. Click **"Create Repl"**
3. Select **"Import from GitHub"**
4. Paste this URL:
   ```
   https://github.com/wachtendonk/job-title-scraper
   ```
5. Click **"Import from GitHub"**

## Step 2: Replit Will Auto-Configure

Replit will automatically:
- Detect Python as the language
- Read the `.replit` configuration file
- Install dependencies from `requirements.txt`
- Set up the run command: `python app.py`

## Step 3: Run the Application

1. Click the **"Run"** button
2. Wait for dependencies to install (first run only)
3. The app will start on port 5000
4. Replit will show a preview window

## Step 4: Access Your App

Your app will be available at:
```
https://job-title-scraper.YOUR_USERNAME.repl.co
```

## Step 5: Use the Scraper

1. Upload your Excel/CSV file with contact data
2. Map the columns (auto-detected)
3. Enter your Perplexity or OpenAI API key
4. Click "Start Enrichment"
5. Download the enriched file

## Getting API Keys

### Perplexity (Recommended - Cheaper)
- Go to: https://www.perplexity.ai/settings/api
- Create API key
- Add credits (pay-as-you-go)
- Cost: ~$0.006 per search

### OpenAI (Alternative)
- Go to: https://platform.openai.com/api-keys
- Create API key
- Add credits
- Cost: ~$0.01 per search

## Troubleshooting

**Issue**: Dependencies not installing
- **Solution**: Click "Shell" and run: `pip install -r requirements.txt`

**Issue**: Port 5000 not accessible
- **Solution**: Replit should auto-configure. Check `.replit` file.

**Issue**: App crashes on start
- **Solution**: Check the Console for errors. Ensure all files were imported.

## Features

✅ Smart email pattern detection (free, no API calls)
✅ AI-powered web search for accurate job titles
✅ Intelligent caching to avoid duplicate lookups
✅ Support for Excel, CSV, and tab-delimited files
✅ Confidence scoring for each result
✅ Beautiful, responsive web interface

## Cost Estimates

For 1000 records with hybrid approach:
- **Perplexity**: ~$1.90
- **OpenAI**: ~$3.00

## Support

- 📖 Full documentation: See `README.md`
- 🚀 Deployment guide: See `DEPLOYMENT_GUIDE.md`
- 🏗️ Architecture: See `system_architecture.md`
- 💻 GitHub: https://github.com/wachtendonk/job-title-scraper

---

**You're ready to enrich your contact data!** 🎉
