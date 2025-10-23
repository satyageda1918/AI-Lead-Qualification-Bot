#!/usr/bin/env python3
"""
Test script to verify CSV parsing works correctly.
"""

import pandas as pd
import ast
import json

def test_csv_parsing():
    """Test the CSV parsing with our fixes."""
    print("Testing CSV parsing...")
    
    try:
        # Read the CSV file
        df = pd.read_csv("data/training_data/crm_data.csv")
        print(f"✅ Loaded CSV with {len(df)} rows")
        
        # Test parsing the first row
        row = df.iloc[0]
        print(f"Testing row 0: {row.get('intent', 'unknown')} intent")
        
        # Test messages parsing
        messages_str = row.get('messages', '[]')
        if messages_str and messages_str != '[]':
            # Clean up the string - replace escaped quotes and fix formatting
            messages_str = messages_str.replace("\\'", "'").replace('\\"', '"')
            # Remove outer quotes if present
            if messages_str.startswith('"') and messages_str.endswith('"'):
                messages_str = messages_str[1:-1]
            try:
                messages = ast.literal_eval(messages_str)
                print(f"✅ Messages parsed successfully: {len(messages)} messages")
                print(f"   First message: {messages[0]['content'][:50]}...")
            except Exception as e:
                # Fallback to json.loads if ast.literal_eval fails
                messages = json.loads(messages_str)
                print(f"✅ Messages parsed with JSON fallback: {len(messages)} messages")
        else:
            messages = []
            print("✅ Empty messages handled correctly")
        
        # Test lead_info parsing
        lead_info_str = row.get('lead_info', '{}')
        if lead_info_str and lead_info_str != '{}':
            # Clean up the string
            lead_info_str = lead_info_str.replace("\\'", "'").replace('\\"', '"')
            if lead_info_str.startswith('"') and lead_info_str.endswith('"'):
                lead_info_str = lead_info_str[1:-1]
            try:
                lead_info = ast.literal_eval(lead_info_str)
                print(f"✅ Lead info parsed successfully: {len(lead_info)} fields")
                print(f"   Lead name: {lead_info.get('name', 'N/A')}")
            except Exception as e:
                lead_info = json.loads(lead_info_str)
                print(f"✅ Lead info parsed with JSON fallback: {len(lead_info)} fields")
        else:
            lead_info = {}
            print("✅ Empty lead_info handled correctly")
        
        # Test behavioral_data parsing
        behavioral_data_str = row.get('behavioral_data', '{}')
        if behavioral_data_str and behavioral_data_str != '{}':
            # Clean up the string
            behavioral_data_str = behavioral_data_str.replace("\\'", "'").replace('\\"', '"')
            if behavioral_data_str.startswith('"') and behavioral_data_str.endswith('"'):
                behavioral_data_str = behavioral_data_str[1:-1]
            try:
                behavioral_data = ast.literal_eval(behavioral_data_str)
                print(f"✅ Behavioral data parsed successfully: {len(behavioral_data)} fields")
                print(f"   Pages visited: {behavioral_data.get('pages_visited', 0)}")
            except Exception as e:
                behavioral_data = json.loads(behavioral_data_str)
                print(f"✅ Behavioral data parsed with JSON fallback: {len(behavioral_data)} fields")
        else:
            behavioral_data = {}
            print("✅ Empty behavioral_data handled correctly")
        
        print("\n🎉 All parsing tests passed!")
        return True
        
    except Exception as e:
        print(f"❌ CSV parsing test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_csv_parsing()
