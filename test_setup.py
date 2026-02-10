"""
Test Script - Verify Installation and Setup
Run this to ensure everything is configured correctly
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("🔍 Testing package imports...")
    
    packages = {
        'pandas': 'pandas',
        'numpy': 'numpy', 
        'matplotlib': 'matplotlib.pyplot',
        'anthropic': 'anthropic (optional)',
        'openai': 'openai (optional)'
    }
    
    results = {}
    for package, display_name in packages.items():
        try:
            if package == 'matplotlib':
                __import__('matplotlib.pyplot')
            else:
                __import__(package)
            results[display_name] = '✅ Installed'
        except ImportError:
            if 'optional' in display_name:
                results[display_name] = '⚠️  Not installed (optional)'
            else:
                results[display_name] = '❌ NOT INSTALLED'
    
    for package, status in results.items():
        print(f"   {package}: {status}")
    
    required_missing = [p for p, s in results.items() if '❌' in s]
    return len(required_missing) == 0

def test_data_files():
    """Test if data files exist"""
    print("\n🔍 Testing data files...")
    
    files = {
        'data/sales.csv': 'Sales data',
        'data/costs.csv': 'Costs data',
        'data/products.csv': 'Products data'
    }
    
    results = {}
    for filepath, description in files.items():
        if os.path.exists(filepath):
            results[description] = '✅ Found'
        else:
            results[description] = '❌ NOT FOUND'
    
    for file, status in results.items():
        print(f"   {file}: {status}")
    
    missing = [f for f, s in results.items() if '❌' in s]
    return len(missing) == 0

def test_api_configuration():
    """Test API configuration"""
    print("\n🔍 Testing API configuration...")
    
    anthropic_key = os.getenv('ANTHROPIC_API_KEY')
    openai_key = os.getenv('OPENAI_API_KEY')
    llm_provider = os.getenv('LLM_PROVIDER', 'anthropic')
    
    results = {}
    
    if llm_provider == 'anthropic':
        if anthropic_key:
            results['Anthropic API Key'] = '✅ Set'
        else:
            results['Anthropic API Key'] = '❌ NOT SET'
    elif llm_provider == 'openai':
        if openai_key:
            results['OpenAI API Key'] = '✅ Set'
        else:
            results['OpenAI API Key'] = '❌ NOT SET'
    
    results['LLM Provider'] = f"✅ {llm_provider}"
    
    for config, status in results.items():
        print(f"   {config}: {status}")
    
    if llm_provider == 'anthropic' and not anthropic_key:
        print("\n   💡 Set your API key:")
        print("      export ANTHROPIC_API_KEY='your-key-here'")
        return False
    elif llm_provider == 'openai' and not openai_key:
        print("\n   💡 Set your API key:")
        print("      export OPENAI_API_KEY='your-key-here'")
        return False
    
    return True

def test_modules():
    """Test if all project modules can be imported"""
    print("\n🔍 Testing project modules...")
    
    modules = [
        'config',
        'modules.data_processing',
        'agents.analysis_agent',
        'agents.reasoning_agent',
        'agents.recommendation_agent',
        'agents.validation_agent',
        'modules.decision_intelligence',
        'modules.reporting'
    ]
    
    results = {}
    for module in modules:
        try:
            __import__(module)
            results[module] = '✅ OK'
        except Exception as e:
            results[module] = f'❌ ERROR: {str(e)[:30]}'
    
    for module, status in results.items():
        print(f"   {module}: {status}")
    
    errors = [m for m, s in results.items() if '❌' in s]
    return len(errors) == 0

def test_data_loading():
    """Test if data can be loaded"""
    print("\n🔍 Testing data loading...")
    
    try:
        from modules.data_processing import DataProcessor
        
        processor = DataProcessor()
        success = processor.load_data()
        
        if success:
            print("   ✅ Data loaded successfully")
            print(f"      Sales records: {len(processor.sales_df)}")
            print(f"      Cost records: {len(processor.costs_df)}")
            print(f"      Products: {len(processor.products_df)}")
            return True
        else:
            print("   ❌ Data loading failed")
            return False
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
        return False

def run_all_tests():
    """Run all verification tests"""
    print("="*60)
    print("🧪 AUTONOMOUS BUSINESS ANALYST - VERIFICATION TESTS")
    print("="*60)
    
    tests = [
        ("Package Imports", test_imports),
        ("Data Files", test_data_files),
        ("API Configuration", test_api_configuration),
        ("Project Modules", test_modules),
        ("Data Loading", test_data_loading)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ {test_name} test crashed: {str(e)}")
            results.append((test_name, False))
    
    # Final summary
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    print("\n" + "="*60)
    if all_passed:
        print("✅ ALL TESTS PASSED - System is ready!")
        print("\nRun the main analysis with:")
        print("   python main.py")
    else:
        print("❌ SOME TESTS FAILED - Please fix issues above")
        print("\nRefer to README.md for troubleshooting")
    print("="*60)
    
    return all_passed

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
