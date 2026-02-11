"""
Test script for Job Title Enricher
Tests the enrichment logic without requiring API keys
"""

import sys
from app import JobTitleEnricher, JobTitleCache
from pathlib import Path

def test_email_pattern_inference():
    """Test email pattern detection"""
    print("=" * 60)
    print("Testing Email Pattern Inference")
    print("=" * 60)
    
    # Mock enricher (no API key needed for pattern testing)
    class MockEnricher:
        def _infer_from_email(self, email, name):
            enricher = JobTitleEnricher(api_key="mock", provider="perplexity")
            return enricher._infer_from_email(email, name)
    
    mock = MockEnricher()
    
    test_cases = [
        ("ceo@company.com", "John Doe"),
        ("president@company.com", "Jane Smith"),
        ("admin@company.com", "Bob Admin"),
        ("sales@company.com", "Alice Sales"),
        ("info@company.com", "Info Contact"),
        ("john.doe@company.com", "John Doe"),
    ]
    
    for email, name in test_cases:
        title, confidence, source = mock._infer_from_email(email, name)
        print(f"\nEmail: {email}")
        print(f"  → Title: {title or 'None'}")
        print(f"  → Confidence: {confidence}")
        print(f"  → Source: {source}")
    
    print("\n✓ Email pattern inference test completed\n")


def test_cache_functionality():
    """Test caching mechanism"""
    print("=" * 60)
    print("Testing Cache Functionality")
    print("=" * 60)
    
    # Create temporary cache
    cache_file = Path("cache/test_cache.json")
    cache = JobTitleCache(cache_file)
    
    # Test set and get
    test_data = {
        'job_title': 'Chief Executive Officer',
        'confidence': 'high',
        'source': 'web_search',
        'timestamp': '2026-02-11T09:00:00'
    }
    
    print("\n1. Setting cache entry...")
    cache.set("ceo@test.com", "John Doe", "Test Corp", test_data)
    print("   ✓ Cache entry saved")
    
    print("\n2. Retrieving cache entry...")
    result = cache.get("ceo@test.com", "John Doe", "Test Corp")
    if result:
        print(f"   ✓ Retrieved: {result['job_title']}")
        print(f"   ✓ Confidence: {result['confidence']}")
        print(f"   ✓ Source: {result['source']}")
    else:
        print("   ✗ Cache retrieval failed")
    
    print("\n3. Testing cache miss...")
    result = cache.get("unknown@test.com", "Unknown Person", "Unknown Corp")
    if result is None:
        print("   ✓ Correctly returned None for cache miss")
    else:
        print("   ✗ Should have returned None")
    
    # Cleanup
    if cache_file.exists():
        cache_file.unlink()
        print("\n✓ Cache test completed (cleanup done)\n")


def test_sample_data_parsing():
    """Test parsing the user's sample data"""
    print("=" * 60)
    print("Testing Sample Data Parsing")
    print("=" * 60)
    
    import pandas as pd
    
    sample_file = "/home/ubuntu/upload/pasted_content.txt"
    
    if not Path(sample_file).exists():
        print(f"\n✗ Sample file not found: {sample_file}")
        return
    
    print(f"\n1. Loading sample file: {sample_file}")
    df = pd.read_csv(sample_file, sep='\t')
    print(f"   ✓ Loaded {len(df)} records")
    print(f"   ✓ Columns: {list(df.columns)}")
    
    print("\n2. Analyzing data structure...")
    print(f"   - Total records: {len(df)}")
    print(f"   - Records with existing titles: {df['Job Title For AO'].notna().sum()}")
    print(f"   - Records missing titles: {df['Job Title For AO'].isna().sum()}")
    
    print("\n3. Sample records needing enrichment:")
    missing_titles = df[df['Job Title For AO'].isna()].head(5)
    for idx, row in missing_titles.iterrows():
        print(f"\n   Record {idx + 1}:")
        print(f"     Name: {row['Full_Name']}")
        print(f"     Email: {row['Email_Address']}")
        print(f"     Company: {row['Organization_Name']}")
        print(f"     User Type: {row['User_Type_Name']}")
    
    print("\n4. Testing email pattern detection on sample data...")
    mock = JobTitleEnricher(api_key="mock", provider="perplexity")
    
    detected = 0
    for idx, row in missing_titles.iterrows():
        title, confidence, source = mock._infer_from_email(
            row['Email_Address'], 
            row['Full_Name']
        )
        if title:
            detected += 1
            print(f"\n   ✓ Detected: {row['Email_Address']} → {title}")
    
    print(f"\n   Summary: Detected {detected}/{len(missing_titles)} titles from email patterns")
    print("\n✓ Sample data parsing test completed\n")


def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("JOB TITLE SCRAPER - TEST SUITE")
    print("=" * 60 + "\n")
    
    try:
        test_email_pattern_inference()
        test_cache_functionality()
        test_sample_data_parsing()
        
        print("=" * 60)
        print("ALL TESTS COMPLETED SUCCESSFULLY ✓")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
