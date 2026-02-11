# Deployment Guide - Job Title Scraper

This guide walks you through deploying your Job Title Scraper to Replit or running it locally.

## Quick Start Summary

Your job title scraper is a **Flask web application** that uses **Perplexity or OpenAI APIs** to enrich contact data with job titles through intelligent web search. The system combines email pattern analysis with AI-powered web search to maximize accuracy while minimizing costs.

## Deployment Option 1: Replit (Recommended for Easy Hosting)

Replit provides free hosting with a simple deployment process. Perfect for sharing with your team or running as a web service.

### Step 1: Create a Replit Account

1. Go to [https://replit.com](https://replit.com)
2. Sign up for a free account (or log in if you have one)

### Step 2: Create a New Repl

1. Click **"Create Repl"** button
2. Choose **"Import from GitHub"** or **"Upload files"**
3. Name your Repl: `job-title-scraper`
4. Choose template: **Python**

### Step 3: Upload Files

Upload all files from the `job-title-scraper` folder:

```
Required Files:
├── app.py                    (Main application)
├── requirements.txt          (Dependencies)
├── .replit                   (Replit configuration)
├── README.md                 (Documentation)
├── templates/
│   └── index.html           (Web interface)
```

**How to upload:**
- Click the **"Files"** icon in the left sidebar
- Click the **three dots** menu → **"Upload file"**
- Upload each file to the correct location
- Create folders: `templates/`, `data/`, `cache/`, `static/`

### Step 4: Configure Replit

The `.replit` file is already configured, but verify:

```toml
run = "python app.py"
language = "python3"
entrypoint = "app.py"

[[ports]]
localPort = 5000
externalPort = 80
```

### Step 5: Install Dependencies

Replit will automatically install dependencies from `requirements.txt` when you run the app. If not, you can manually run:

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

1. Click the **"Run"** button at the top
2. Wait for the server to start (you'll see: `Running on http://0.0.0.0:5000`)
3. Replit will show a preview window with your app
4. Click **"Open in new tab"** to use the full interface

### Step 7: Share Your App

1. Your app URL will be: `https://job-title-scraper.YOUR_USERNAME.repl.co`
2. Share this URL with your team
3. Anyone with the link can use the scraper

### Replit Tips

- **Always On**: Upgrade to Replit Hacker plan to keep your app running 24/7
- **Secrets**: Store API keys in Replit Secrets (not recommended for this app since users enter their own keys)
- **Database**: The cache is stored in `cache/job_title_cache.json` and persists across sessions
- **Logs**: View console output in the bottom panel for debugging

---

## Deployment Option 2: Run Locally

Perfect for personal use or if you want full control over the environment.

### Step 1: Prerequisites

Ensure you have installed:
- **Python 3.11+** ([Download](https://www.python.org/downloads/))
- **pip** (comes with Python)

Verify installation:
```bash
python3 --version
pip3 --version
```

### Step 2: Download the Application

Download the `job-title-scraper` folder to your computer.

### Step 3: Install Dependencies

Open terminal/command prompt and navigate to the folder:

```bash
cd /path/to/job-title-scraper
pip3 install -r requirements.txt
```

### Step 4: Run the Application

```bash
python3 app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
 * Running on http://127.0.0.1:5000
```

### Step 5: Access the Application

Open your browser and go to:
```
http://localhost:5000
```

### Step 6: Stop the Application

Press `Ctrl+C` in the terminal to stop the server.

---

## Deployment Option 3: Cloud Hosting (Advanced)

For production deployments with custom domains and scaling.

### Railway

1. Go to [Railway.app](https://railway.app)
2. Create a new project
3. Connect your GitHub repository or upload files
4. Railway will auto-detect Python and deploy
5. Set environment variables if needed
6. Your app will be live at: `https://your-app.railway.app`

### Heroku

1. Install [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Create `Procfile`:
   ```
   web: python app.py
   ```
3. Deploy:
   ```bash
   heroku create job-title-scraper
   git push heroku main
   ```

### Vercel (Serverless)

Requires modification to work with serverless functions. Not recommended for this app due to stateful caching.

---

## API Key Setup

Your users will need API keys from either Perplexity or OpenAI.

### Perplexity API (Recommended)

**Why Perplexity:**
- Cheaper: ~$0.006 per search vs OpenAI's $0.01
- Faster: Optimized for web search
- Accurate: Built specifically for search tasks

**How to get API key:**

1. Go to [https://www.perplexity.ai](https://www.perplexity.ai)
2. Sign up or log in
3. Navigate to **Settings** → **API**
4. Click **"Generate API Key"**
5. Add credits to your account (pay-as-you-go)
6. Copy the API key

**Pricing:**
- Sonar model: $1 per 1M input tokens, $1 per 1M output tokens
- Average search: ~$0.006 per query
- Request fee: $0.005 per search

**Example cost for 1000 records:**
- With hybrid approach: ~$1.90
- With Perplexity-only: ~$6.00

### OpenAI API

**Why OpenAI:**
- Very accurate: GPT-4 level reasoning
- Reliable: Established provider
- Flexible: Can use different models

**How to get API key:**

1. Go to [https://platform.openai.com](https://platform.openai.com)
2. Sign up or log in
3. Navigate to **API Keys**
4. Click **"Create new secret key"**
5. Add credits to your account
6. Copy the API key

**Pricing:**
- GPT-4o-mini: $0.40 per 1M input tokens, $1.60 per 1M output tokens
- Web search tool: $10 per 1K calls
- Average search: ~$0.01 per query

**Example cost for 1000 records:**
- With hybrid approach: ~$3.00
- With OpenAI-only: ~$12.00

---

## Configuration Options

### Environment Variables (Optional)

Create a `.env` file for local development:

```bash
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here

# Server Configuration
HOST=0.0.0.0
PORT=5000
```

### Rate Limiting

The default delay between API calls is **0.5 seconds**. Modify in `app.py`:

```python
def enrich_batch(self, records: List[Dict], delay: float = 0.5):
    # Change delay to your preference
    # 0.5 = 2 requests per second
    # 1.0 = 1 request per second
```

### Cache Settings

Cache is stored in `cache/job_title_cache.json`. To clear cache:

```bash
rm cache/job_title_cache.json
```

Or implement automatic cache expiration by modifying the cache logic in `app.py`.

---

## Testing Your Deployment

### Test 1: Upload File

1. Open the web interface
2. Upload the sample file: `pasted_content.txt`
3. Verify it shows 108 records with correct columns

### Test 2: Column Mapping

1. Check auto-detection mapped:
   - Full Name → `Full_Name`
   - Email Address → `Email_Address`
   - Company → `Organization_Name`
   - Existing Title → `Job Title For AO`

### Test 3: Mock Enrichment (No API Key)

Run the test script:
```bash
python3 test_enricher.py
```

Should show:
- ✓ Email pattern inference working
- ✓ Cache functionality working
- ✓ Sample data parsing working

### Test 4: Real Enrichment (With API Key)

1. Get a Perplexity or OpenAI API key
2. Upload a small test file (5-10 records)
3. Enter your API key
4. Run enrichment
5. Verify results have job titles with confidence scores

---

## Troubleshooting

### Issue: "ModuleNotFoundError"

**Solution:** Install dependencies
```bash
pip3 install -r requirements.txt
```

### Issue: "Port 5000 already in use"

**Solution:** Change port in `app.py`:
```python
app.run(host='0.0.0.0', port=8000, debug=True)
```

### Issue: "API Error" during enrichment

**Causes:**
- Invalid API key
- Insufficient credits
- Rate limiting

**Solution:**
- Verify API key is correct
- Check account has credits
- Increase delay between requests

### Issue: Low accuracy / many "Unknown" results

**Solutions:**
- Ensure input data has accurate names and company names
- Try switching from Perplexity to OpenAI
- Check if contacts have public LinkedIn profiles
- Verify email addresses are valid

### Issue: File upload fails

**Solutions:**
- Check file size < 16MB
- Verify file format (.xlsx, .csv, .txt)
- Ensure file has required columns
- Check for special characters in file name

---

## Security Best Practices

### For Production Deployment:

1. **Add Authentication**
   - Implement user login
   - Use Flask-Login or similar
   - Protect API endpoints

2. **Secure API Keys**
   - Never commit API keys to Git
   - Use environment variables
   - Implement key rotation

3. **File Upload Security**
   - Validate file types strictly
   - Scan for malware
   - Limit file sizes
   - Auto-delete old files

4. **HTTPS Only**
   - Use SSL/TLS certificates
   - Redirect HTTP to HTTPS
   - Enable HSTS headers

5. **Rate Limiting**
   - Limit requests per IP
   - Implement CAPTCHA for abuse prevention
   - Monitor usage patterns

---

## Monitoring & Maintenance

### Logs

View application logs:
```bash
# Local
python3 app.py

# Replit
Check console in bottom panel

# Railway/Heroku
Use platform's log viewer
```

### Cache Management

Monitor cache size:
```bash
ls -lh cache/job_title_cache.json
```

Clear cache periodically:
```bash
rm cache/job_title_cache.json
```

### Backup

Backup enriched files:
```bash
cp -r data/ backup/data_$(date +%Y%m%d)/
```

---

## Scaling Considerations

### For Large Datasets (10,000+ records)

1. **Batch Processing**
   - Split files into smaller batches
   - Process overnight
   - Implement queue system (Celery + Redis)

2. **Database Caching**
   - Replace JSON cache with SQLite/PostgreSQL
   - Index by email hash
   - Implement TTL (time-to-live)

3. **Parallel Processing**
   - Use async/await for API calls
   - Implement worker pools
   - Respect API rate limits

4. **Cost Optimization**
   - Deduplicate before processing
   - Use cheaper models for simple cases
   - Implement confidence thresholds

---

## Support & Resources

### Documentation
- **README.md**: User guide and features
- **DEPLOYMENT_GUIDE.md**: This file
- **system_architecture.md**: Technical architecture

### API Documentation
- [Perplexity API Docs](https://docs.perplexity.ai)
- [OpenAI API Docs](https://platform.openai.com/docs)

### Community
- Flask: [https://flask.palletsprojects.com](https://flask.palletsprojects.com)
- Replit: [https://replit.com/community](https://replit.com/community)

---

## Next Steps

1. ✅ Deploy to Replit or run locally
2. ✅ Test with sample data
3. ✅ Get API key (Perplexity recommended)
4. ✅ Process your real data
5. ✅ Monitor costs and accuracy
6. ✅ Optimize based on results

**You're ready to start enriching your contact data!** 🚀
