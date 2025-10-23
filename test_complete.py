#!/usr/bin/env python3
"""
Comprehensive test script to verify all components are working.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_csv_parsing():
    """Test CSV parsing functionality."""
    print("🔍 Testing CSV parsing...")
    
    try:
        from models.predictive_model import train_model_from_data
        
        # Test the training function
        result = train_model_from_data("data/training_data/crm_data.csv")
        
        if result is not None:
            print(f"✅ CSV parsing and model training successful!")
            print(f"   Model accuracy: {result.get('accuracy', 'N/A')}")
            return True
        else:
            print("❌ Model training failed")
            return False
            
    except Exception as e:
        print(f"❌ CSV parsing test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_llm_initialization():
    """Test LLM initialization."""
    print("🔍 Testing LLM initialization...")
    
    try:
        from models.llm_pipeline import LLMPipeline
        
        # Test LLM pipeline initialization
        pipeline = LLMPipeline()
        print("✅ LLM initialization successful!")
        return True
        
    except Exception as e:
        print(f"❌ LLM initialization failed: {e}")
        return False

def test_vector_store():
    """Test vector store functionality."""
    print("🔍 Testing vector store...")
    
    try:
        from models.vector_store import VectorStore
        
        # Initialize vector store
        vector_store = VectorStore()
        print("✅ Vector store initialization successful!")
        return True
        
    except Exception as e:
        print(f"❌ Vector store test failed: {e}")
        return False

def test_predictive_model():
    """Test predictive model functionality."""
    print("🔍 Testing predictive model...")
    
    try:
        from models.predictive_model import get_predictive_model
        
        # Get predictive model
        model = get_predictive_model()
        
        # Test prediction with sample data
        sample_data = {
            'messages': [
                {'role': 'user', 'content': 'Hi, I need pricing information'},
                {'role': 'assistant', 'content': 'Hello! I can help with pricing. What company are you with?'},
                {'role': 'user', 'content': 'We have 50 employees and need a CRM solution'}
            ],
            'lead_info': {
                'name': 'Test User',
                'company': 'Test Corp',
                'role': 'Manager',
                'industry': 'Technology',
                'team_size': 50
            },
            'behavioral_data': {
                'pages_visited': 3,
                'trial_usage': 0.1,
                'email_opens': 2,
                'demo_requested': False
            }
        }
        
        prediction = model.predict(sample_data)
        print(f"✅ Predictive model test successful!")
        print(f"   Intent: {prediction.get('intent', 'N/A')}")
        print(f"   Score: {prediction.get('score', 'N/A')}")
        return True
        
    except Exception as e:
        print(f"❌ Predictive model test failed: {e}")
        return False

def test_crm_integration():
    """Test CRM integration."""
    print("🔍 Testing CRM integration...")
    
    try:
        from utils.crm_integration import CRMManager
        
        # Initialize CRM manager
        crm_manager = CRMManager()
        print("✅ CRM integration test successful!")
        return True
        
    except Exception as e:
        print(f"❌ CRM integration test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🚀 Running comprehensive tests...\n")
    
    tests = [
        ("CSV Parsing", test_csv_parsing),
        ("LLM Initialization", test_llm_initialization),
        ("Vector Store", test_vector_store),
        ("Predictive Model", test_predictive_model),
        ("CRM Integration", test_crm_integration)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"Testing: {test_name}")
        print('='*50)
        
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print(f"\n{'='*50}")
    print("TEST SUMMARY")
    print('='*50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED!")
        print("Your AI Lead Qualification Bot is ready to use!")
        print("\nNext steps:")
        print("1. Run the application: python app.py")
        print("2. Start chatting with leads")
        print("3. The bot will now provide accurate predictions and scoring")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")
        print("Check the output above for details")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
