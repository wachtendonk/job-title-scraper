# Job Title Scraper

A lightweight web application that enriches contact data with accurate job titles using AI-powered web search (Perplexity or OpenAI).

## Features

- **Smart Enrichment**: Uses a hybrid approach combining email pattern analysis and web search
- **Multiple AI Providers**: Support for Perplexity (recommended) and OpenAI
- **Intelligent Caching**: Avoids duplicate API calls by caching results
- **User-Friendly Interface**: Simple 5-step process with drag-and-drop file upload
- **Flexible Input**: Supports Excel (.xlsx), CSV (.csv), and tab-delimited (.txt) files
- **Detailed Results**: Provides confidence scores and data sources for each enrichment
- **Cost-Effective**: Estimates costs before processing and uses smart strategies to minimize API calls

## System Architecture

### Enrichment Strategy

The scraper uses a **hybrid approach** to maximize accuracy while minimizing costs:

1. **Email Pattern Analysis** (Free, Fast)
   - Detects common patterns like `ceo@`, `president@`, `admin@`
   - Returns medium-confidence results for obvious cases
   - No API calls required

2. **Web Search** (Paid, High Accuracy)
   - For uncertain cases, performs targeted web searches
   - Queries LinkedIn and company websites
   - Returns high-confidence results with sources

3. **Smart Caching**
   - Caches all results to avoid duplicate lookups
   - Persistent across sessions
   - Saves costs on repeated processing

### Data Flow

```
Upload File → Parse Data → Map Columns → Configure API → Enrich Records → Download Results
```

Each record goes through:
```
Check Existing Title → Check Cache → Email Pattern Analysis → Web Search (if needed) → Cache Result
```

## Installation

### Option 1: Run Locally

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   ```
   http://localhost:5000
   ```

### Option 2: Deploy to Replit

1. **Create a new Repl**
   - Go to [Replit](https://replit.com)
   - Click "Create Repl"
   - Choose "Import from GitHub" or upload files

2. **Upload all files**
   - `app.py`
   - `requirements.txt`
   - `templates/index.html`
   - Create folders: `data/`, `cache/`, `static/`

3. **Configure Replit**
   - In `.replit` file, set run command: `python app.py`
   - Replit will auto-install dependencies from `requirements.txt`

4. **Run the application**
   - Click "Run" button
   - Your app will be available at the Replit URL

## Usage Guide

### Step 1: Prepare Your Data

Your input file should contain at minimum:
- **Full Name** (e.g., "John Smith")
- **Email Address** (e.g., "john@company.com")
- **Company/Organization** (e.g., "Acme Corp")
- **Existing Job Title** (optional - will be preserved if present)

Example Excel/CSV structure:
```
Full_Name          | Email_Address        | Organization_Name    | Job Title For AO
John Smith         | john@acme.com        | Acme Corp           |
Jane Doe           | ceo@techstart.com    | TechStart Inc       |
Bob Johnson        | bob@widgets.com      | Widgets LLC         | Manager
```

### Step 2: Upload File

1. Open the web application
2. Click the upload zone or drag and drop your file
3. Supported formats: `.xlsx`, `.csv`, `.txt` (tab-delimited)
4. Maximum file size: 16MB

### Step 3: Map Columns

1. The system will auto-detect common column names
2. Verify or adjust the mapping:
   - **Full Name** → Your name column
   - **Email Address** → Your email column
   - **Company/Organization** → Your company column
   - **Existing Job Title** → Your existing title column (optional)
3. Preview the first 10 rows to confirm

### Step 4: Configure API

1. **Choose AI Provider**:
   - **Perplexity** (Recommended): ~$0.006 per search, fast and accurate
   - **OpenAI**: ~$0.01 per search, very accurate but slightly more expensive

2. **Enter API Key**:
   - Get Perplexity API key: [https://www.perplexity.ai/settings/api](https://www.perplexity.ai/settings/api)
   - Get OpenAI API key: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
   - Your key is used only for this session and never stored

3. **Review Cost Estimate**:
   - The system shows estimated cost based on your file size
   - Actual cost may be lower due to caching and email pattern detection

### Step 5: Process & Download

1. Click "Start Enrichment"
2. Wait for processing (progress bar shows status)
3. Review statistics:
   - Total records processed
   - Job titles found
   - Confidence breakdown
   - Success rate
4. Download enriched file

### Output Format

The enriched file includes all original columns plus:

| Column Name | Description | Example |
|-------------|-------------|---------|
| `enriched_job_title` | The discovered job title | "Chief Executive Officer" |
| `confidence` | Confidence level | "high", "medium", "low" |
| `data_source` | Where the title was found | "web_search", "email_pattern", "cached", "existing" |
| `last_updated` | Timestamp of enrichment | "2026-02-11T09:30:00" |

## API Setup

### Perplexity API (Recommended)

1. Go to [Perplexity Settings](https://www.perplexity.ai/settings/api)
2. Create an account or sign in
3. Generate an API key
4. Add credits to your account (pay-as-you-go)
5. Copy the API key and paste it in the web interface

**Pricing**: ~$0.006 per search query

### OpenAI API

1. Go to [OpenAI Platform](https://platform.openai.com)
2. Create an account or sign in
3. Navigate to [API Keys](https://platform.openai.com/api-keys)
4. Create a new API key
5. Add credits to your account
6. Copy the API key and paste it in the web interface

**Pricing**: ~$0.01 per search query + token costs

## Cost Optimization Tips

1. **Use the hybrid approach**: Let the system try email pattern detection first
2. **Enable caching**: Process the same file multiple times without extra cost
3. **Clean your data**: Remove duplicates before uploading
4. **Preserve existing titles**: The system won't search for records that already have titles
5. **Choose Perplexity**: It's 40% cheaper than OpenAI for this use case

## Troubleshooting

### File Upload Issues

**Problem**: "Invalid file type" error
- **Solution**: Ensure your file is `.xlsx`, `.csv`, or `.txt` format

**Problem**: File too large
- **Solution**: Split your file into smaller batches (< 16MB each)

### API Issues

**Problem**: "API error" during enrichment
- **Solution**: Check your API key is valid and has credits

**Problem**: Rate limiting errors
- **Solution**: The system includes automatic rate limiting, but you can reduce batch size

### Results Issues

**Problem**: Low accuracy / many "Unknown" results
- **Solution**: 
  - Ensure names and company names are accurate in your input
  - Try switching to OpenAI for better accuracy
  - Check if the contacts have public LinkedIn profiles

**Problem**: Missing results
- **Solution**: Some contacts may not have public information available

## Privacy & Security

- **API Keys**: Never stored on the server, only used during your session
- **File Data**: Uploaded files are stored temporarily and can be deleted after processing
- **No Tracking**: We don't track or store your contact data
- **Local Deployment**: Run locally for complete privacy

## Technical Details

### Architecture

- **Backend**: Python 3.11+ with Flask
- **Frontend**: HTML5, Bootstrap 5, Vanilla JavaScript
- **Data Processing**: Pandas for Excel/CSV handling
- **API Clients**: httpx for Perplexity, OpenAI SDK for OpenAI
- **Caching**: JSON file-based cache with MD5 hashing

### File Structure

```
job-title-scraper/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # This file
├── templates/
│   └── index.html        # Web interface
├── static/
│   ├── css/             # Custom styles (optional)
│   └── js/              # Custom scripts (optional)
├── data/                # Uploaded and output files
└── cache/               # Job title cache
    └── job_title_cache.json
```

### API Endpoints

- `GET /` - Home page
- `POST /upload` - Upload and parse file
- `POST /enrich` - Start enrichment process
- `GET /download/<filename>` - Download enriched file

## Limitations

- Maximum file size: 16MB
- Requires valid API key (Perplexity or OpenAI)
- Accuracy depends on public availability of contact information
- Rate limits apply based on API provider

## Future Enhancements

- [ ] Add support for more AI providers (Claude, Gemini)
- [ ] Batch processing with pause/resume
- [ ] Export to multiple formats (JSON, Google Sheets)
- [ ] Advanced filtering and validation
- [ ] User authentication for team deployments
- [ ] Webhook notifications for large batches
- [ ] Integration with CRMs (HubSpot, Salesforce)

## Support

For issues or questions:
1. Check this README for common solutions
2. Review the system architecture document
3. Test with a small sample file first
4. Verify your API key has sufficient credits

## License

This project is provided as-is for educational and commercial use.

## Credits

Built with:
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [Pandas](https://pandas.pydata.org/) - Data processing
- [Bootstrap](https://getbootstrap.com/) - UI framework
- [Perplexity API](https://www.perplexity.ai/) - AI-powered search
- [OpenAI API](https://openai.com/) - AI-powered search
