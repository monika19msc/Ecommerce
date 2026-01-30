#!/usr/bin/env python3
# CHG: CHG-NEWPROJECT-2026-001
# REQ: FR-006
# HLD: HLD-INTEGRATION
# LLD: LLD-INTEGRATION
# TEST: ITC-ORDER-001, STC-AVAIL-001, STC-INT-001, UTC-Order-001
# NOTES: Module: Integration Implements Service per LLD specification
"""
Integration Testing Script for New Project
Tests backend health, API endpoints, CORS, and frontend accessibility.
"""
import requests
import time
import subprocess
import os
import sys

# Configuration
BACKEND_URL = "http://localhost:5008"
FRONTEND_URL = "http://localhost:3015"
API_BASE_URL = f"{BACKEND_URL}/api"

    # LLD-FUNC: LLD-INTEGRATION-Frun_test
    # Implements IntegrationService.run_test() per LLD specification
def run_test(name, func):
    print(f"\n🔍 Testing {name}...")
    try:
        result = func()
        if result:
            print(f"✅ {name} passed")
            return True
        else:
            print(f"❌ {name} failed")
            return False
    except Exception as e:
        print(f"❌ {name} failed: {e}")
        return False

    # LLD-FUNC: LLD-INTEGRATION-Ftest_backend_health
    # Implements IntegrationService.test_backend_health() per LLD specification
def test_backend_health():
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=10)
        return response.status_code == 200
    except:
        return False

    # LLD-FUNC: LLD-INTEGRATION-Ftest_backend_api
    # Implements IntegrationService.test_backend_api() per LLD specification
def test_backend_api():
    try:
        # Test projects endpoint
        response = requests.get(f"{API_BASE_URL}/projects", timeout=10)
        if response.status_code != 200:
            return False
        
        # Test project creation
        test_data = {"project_name": "Integration Test Project"}
        response = requests.post(f"{API_BASE_URL}/projects", json=test_data, timeout=10)
        return response.status_code == 200
    except:
        return False

    # LLD-FUNC: LLD-INTEGRATION-Ftest_cors
    # Implements IntegrationService.test_cors() per LLD specification
def test_cors():
    try:
        headers = {"Origin": FRONTEND_URL}
        response = requests.get(f"{API_BASE_URL}/health", headers=headers, timeout=10)
        return response.status_code == 200
    except:
        return False

    # LLD-FUNC: LLD-INTEGRATION-Ftest_frontend_access
    # Implements IntegrationService.test_frontend_access() per LLD specification
def test_frontend_access():
    try:
        response = requests.get(FRONTEND_URL, timeout=10)
        return response.status_code == 200
    except:
        return False

if __name__ == "__main__":
    print("🧪 Running Integration Tests...")
    print("=" * 50)
    
    tests = [
        ("Backend Health", test_backend_health),
        ("Backend API", test_backend_api),
        ("CORS Configuration", test_cors),
        ("Frontend Access", test_frontend_access)
    ]
    
    passed = 0
    total = len(tests)
    
    for name, test_func in tests:
        if run_test(name, test_func):
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All integration tests passed!")
        sys.exit(0)
    else:
        print("❌ Some tests failed!")
        sys.exit(1)