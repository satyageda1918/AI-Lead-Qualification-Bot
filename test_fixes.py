#!/usr/bin/env python3
"""
Test script to verify the fixes for the predictive model training and LLM initialization.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.predictive_model import train_model_from_data
from models.llm_pipeline import LLMPipeline
from config.settings import model_config
from utils.logging import logger

def test_predictive_model_fix():
    """Test that the predictive model training works with the fixed parsing."""
    print("Testing predictive model training fix...")
    
    try:
        # Test the training function
        result = train_model_from_data("data/training_data/crm_data.csv")
        
        if result is not None:
            print("✅ Predictive model training fix successful!")
            return True
        else:
            print("❌ Predictive model training still failed")
            return False
            
    except Exception as e:
        print(f"❌ Predictive model training error: {e}")
        return False

def test_llm_initialization():
    """Test that the LLM can initialize properly."""
    print("Testing LLM initialization...")
    
    try:
        # Test LLM pipeline initialization
        pipeline = LLMPipeline()
        print("✅ LLM initialization successful!")
        return True
        
    except Exception as e:
        print(f"❌ LLM initialization error: {e}")
        return False

def main():
    """Run all tests."""
    print("Running fixes verification tests...\n")
    
    # Test predictive model fix
    predictive_success = test_predictive_model_fix()
    print()
    
    # Test LLM initialization
    llm_success = test_llm_initialization()
    print()
    
    # Summary
    if predictive_success and llm_success:
        print("🎉 All fixes verified successfully!")
        print("The application should now work properly.")
    else:
        print("⚠️  Some issues remain. Check the logs above.")
    
    return predictive_success and llm_success

if __name__ == "__main__":
    main()
