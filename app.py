"""
Job Title Scraper - Main Application
A lightweight tool to enrich contact data with job titles using LLM web search
"""

import os
import json
import hashlib
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pandas as pd
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import httpx

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'data'
app.config['CACHE_FOLDER'] = 'cache'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'xlsx', 'csv', 'txt'}

# Ensure directories exist
Path(app.config['UPLOAD_FOLDER']).mkdir(exist_ok=True)
Path(app.config['CACHE_FOLDER']).mkdir(exist_ok=True)

# Cache file
CACHE_FILE = Path(app.config['CACHE_FOLDER']) / 'job_title_cache.json'


class JobTitleCache:
    """Simple file-based cache for job title lookups"""
    
    def __init__(self, cache_file: Path):
        self.cache_file = cache_file
        self.cache = self._load_cache()
    
    def _load_cache(self) -> Dict:
        """Load cache from file"""
        if self.cache_file.exists():
            try:
                with open(self.cache_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_cache(self):
        """Save cache to file"""
        with open(self.cache_file, 'w') as f:
            json.dump(self.cache, f, indent=2)
    
    def _hash_key(self, email: str, name: str, company: str) -> str:
        """Create hash key for cache lookup"""
        key = f"{email.lower()}|{name.lower()}|{company.lower()}"
        return hashlib.md5(key.encode()).hexdigest()
    
    def get(self, email: str, name: str, company: str) -> Optional[Dict]:
        """Get cached result"""
        key = self._hash_key(email, name, company)
        return self.cache.get(key)
    
    def set(self, email: str, name: str, company: str, result: Dict):
        """Set cache result"""
        key = self._hash_key(email, name, company)
        result['cached_at'] = datetime.now().isoformat()
        self.cache[key] = result
        self._save_cache()


class JobTitleEnricher:
    """Core enrichment engine using LLM web search"""
    
    def __init__(self, api_key: str, provider: str = 'perplexity'):
        self.api_key = api_key
        self.provider = provider
        self.cache = JobTitleCache(CACHE_FILE)
        
        # API endpoints
        self.endpoints = {
            'perplexity': 'https://api.perplexity.ai/chat/completions',
            'openai': 'https://api.openai.com/v1/chat/completions'
        }
    
    def _infer_from_email(self, email: str, name: str) -> Tuple[Optional[str], str, str]:
        """
        Infer job title from email pattern
        Returns: (job_title, confidence, source)
        """
        email_lower = email.lower()
        prefix = email_lower.split('@')[0] if '@' in email_lower else ''
        
        # Common patterns
        patterns = {
            'ceo': 'Chief Executive Officer',
            'president': 'President',
            'cfo': 'Chief Financial Officer',
            'cto': 'Chief Technology Officer',
            'coo': 'Chief Operating Officer',
            'owner': 'Owner',
            'director': 'Director',
            'manager': 'Manager',
            'vp': 'Vice President',
            'admin': 'Administrator',
            'accounting': 'Accountant',
            'sales': 'Sales Representative',
            'hr': 'Human Resources',
            'info': 'Information Contact',
            'support': 'Support Staff',
        }
        
        for pattern, title in patterns.items():
            if pattern in prefix:
                return title, 'medium', 'email_pattern'
        
        return None, 'low', 'none'
    
    def _search_with_perplexity(self, query: str) -> Dict:
        """Search using Perplexity Sonar API"""
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': 'sonar',
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a professional data enrichment assistant. Extract job titles accurately from web search results. Return ONLY the job title, nothing else. If not found, return "Not Found".'
                },
                {
                    'role': 'user',
                    'content': query
                }
            ],
            'temperature': 0.1,
            'max_tokens': 50
        }
        
        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(
                    self.endpoints['perplexity'],
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                data = response.json()
                
                job_title = data['choices'][0]['message']['content'].strip()
                
                # Clean up the response
                if 'not found' in job_title.lower() or len(job_title) > 100:
                    return {'title': None, 'confidence': 'low', 'source': 'web_search_failed'}
                
                return {'title': job_title, 'confidence': 'high', 'source': 'web_search'}
                
        except Exception as e:
            print(f"Perplexity API error: {e}")
            return {'title': None, 'confidence': 'low', 'source': 'api_error'}
    
    def _search_with_openai(self, query: str) -> Dict:
        """Search using OpenAI with web search tool"""
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': 'gpt-4o-mini',
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a professional data enrichment assistant. Use web search to find the person\'s current job title. Return ONLY the job title, nothing else. If not found, return "Not Found".'
                },
                {
                    'role': 'user',
                    'content': query
                }
            ],
            'tools': [
                {
                    'type': 'web_search'
                }
            ],
            'temperature': 0.1,
            'max_tokens': 50
        }
        
        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(
                    self.endpoints['openai'],
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                data = response.json()
                
                job_title = data['choices'][0]['message']['content'].strip()
                
                if 'not found' in job_title.lower() or len(job_title) > 100:
                    return {'title': None, 'confidence': 'low', 'source': 'web_search_failed'}
                
                return {'title': job_title, 'confidence': 'high', 'source': 'web_search'}
                
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return {'title': None, 'confidence': 'low', 'source': 'api_error'}
    
    def enrich_single(self, name: str, email: str, company: str, existing_title: str = '') -> Dict:
        """
        Enrich a single record with job title
        Returns: {
            'job_title': str,
            'confidence': str (high/medium/low),
            'source': str (cached/email_pattern/web_search/etc),
            'timestamp': str
        }
        """
        # Check if already has title
        if existing_title and existing_title.strip():
            return {
                'job_title': existing_title.strip(),
                'confidence': 'high',
                'source': 'existing',
                'timestamp': datetime.now().isoformat()
            }
        
        # Check cache
        cached = self.cache.get(email, name, company)
        if cached:
            cached['source'] = 'cached'
            return cached
        
        # Try email pattern inference first
        inferred_title, confidence, source = self._infer_from_email(email, name)
        
        # If high confidence from email pattern, use it
        if confidence == 'medium' and inferred_title:
            result = {
                'job_title': inferred_title,
                'confidence': confidence,
                'source': source,
                'timestamp': datetime.now().isoformat()
            }
            self.cache.set(email, name, company, result)
            return result
        
        # Otherwise, do web search
        query = f"What is {name}'s current job title at {company}? Search LinkedIn and company website."
        
        if self.provider == 'perplexity':
            search_result = self._search_with_perplexity(query)
        else:
            search_result = self._search_with_openai(query)
        
        # If web search found something, use it
        if search_result['title']:
            result = {
                'job_title': search_result['title'],
                'confidence': search_result['confidence'],
                'source': search_result['source'],
                'timestamp': datetime.now().isoformat()
            }
        else:
            # Fallback to inferred or unknown
            result = {
                'job_title': inferred_title or 'Unknown',
                'confidence': 'low',
                'source': source if inferred_title else 'not_found',
                'timestamp': datetime.now().isoformat()
            }
        
        self.cache.set(email, name, company, result)
        return result
    
    def enrich_batch(self, records: List[Dict], delay: float = 0.5) -> List[Dict]:
        """
        Enrich a batch of records
        records: List of dicts with keys: name, email, company, existing_title
        delay: Delay between API calls (seconds)
        """
        results = []
        
        for i, record in enumerate(records):
            print(f"Processing {i+1}/{len(records)}: {record['name']}")
            
            result = self.enrich_single(
                name=record['name'],
                email=record['email'],
                company=record['company'],
                existing_title=record.get('existing_title', '')
            )
            
            results.append({
                **record,
                'enriched_job_title': result['job_title'],
                'confidence': result['confidence'],
                'data_source': result['source'],
                'last_updated': result['timestamp']
            })
            
            # Rate limiting
            if i < len(records) - 1 and result['source'] in ['web_search', 'api_error']:
                time.sleep(delay)
        
        return results


def allowed_file(filename: str) -> bool:
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and return preview"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Use .xlsx, .csv, or .txt'}), 400
    
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    
    # Parse file
    try:
        if filename.endswith('.csv') or filename.endswith('.txt'):
            df = pd.read_csv(filepath, sep='\t' if filename.endswith('.txt') else ',')
        else:
            df = pd.read_excel(filepath)
        
        # Return preview and column names
        preview = df.head(10).to_dict('records')
        columns = df.columns.tolist()
        
        return jsonify({
            'success': True,
            'filename': filename,
            'columns': columns,
            'preview': preview,
            'total_rows': len(df)
        })
    
    except Exception as e:
        return jsonify({'error': f'Error parsing file: {str(e)}'}), 400


@app.route('/enrich', methods=['POST'])
def enrich_data():
    """Enrich the uploaded data"""
    data = request.json
    
    filename = data.get('filename')
    api_key = data.get('api_key')
    provider = data.get('provider', 'perplexity')
    column_mapping = data.get('column_mapping', {})
    
    if not all([filename, api_key, column_mapping]):
        return jsonify({'error': 'Missing required parameters'}), 400
    
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    try:
        # Load data
        if filename.endswith('.csv') or filename.endswith('.txt'):
            df = pd.read_csv(filepath, sep='\t' if filename.endswith('.txt') else ',')
        else:
            df = pd.read_excel(filepath)
        
        # Map columns
        records = []
        for _, row in df.iterrows():
            records.append({
                'name': row[column_mapping['name']],
                'email': row[column_mapping['email']],
                'company': row[column_mapping['company']],
                'existing_title': row.get(column_mapping.get('existing_title', ''), '')
            })
        
        # Enrich
        enricher = JobTitleEnricher(api_key=api_key, provider=provider)
        enriched_records = enricher.enrich_batch(records)
        
        # Create output dataframe
        output_df = pd.DataFrame(enriched_records)
        
        # Save to file
        output_filename = f"enriched_{filename}"
        output_filepath = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        if output_filename.endswith('.csv'):
            output_df.to_csv(output_filepath, index=False)
        else:
            output_df.to_excel(output_filepath, index=False)
        
        # Generate statistics
        stats = {
            'total': len(enriched_records),
            'found': sum(1 for r in enriched_records if r['enriched_job_title'] != 'Unknown'),
            'high_confidence': sum(1 for r in enriched_records if r['confidence'] == 'high'),
            'medium_confidence': sum(1 for r in enriched_records if r['confidence'] == 'medium'),
            'low_confidence': sum(1 for r in enriched_records if r['confidence'] == 'low'),
        }
        
        return jsonify({
            'success': True,
            'output_filename': output_filename,
            'stats': stats
        })
    
    except Exception as e:
        return jsonify({'error': f'Enrichment error: {str(e)}'}), 500


@app.route('/download/<filename>')
def download_file(filename):
    """Download enriched file"""
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(filepath):
        return jsonify({'error': 'File not found'}), 404
    
    return send_file(filepath, as_attachment=True)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
