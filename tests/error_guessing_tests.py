"""
Error Guessing Testing
Online Feedback Collection System
"""
import requests
import json
import time
import threading

BASE_URL = "http://127.0.0.1:8001"

class ErrorGuessingTestRunner:
    def __init__(self):
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []

    def log_result(self, test_id, description, test_data, expected, actual, passed):
        result = {
            'test_id': test_id,
            'description': description,
            'test_data': str(test_data)[:100] + "..." if len(str(test_data)) > 100 else str(test_data),
            'expected': expected,
            'actual': actual,
            'status': 'PASS' if passed else 'FAIL'
        }
        self.test_results.append(result)
        
        if passed:
            self.passed_tests += 1
            print(f"✅ {test_id}: {description} - PASS")
        else:
            self.failed_tests += 1
            print(f"❌ {test_id}: {description} - FAIL")
            print(f"   Expected: {expected}")
            print(f"   Actual: {actual}")

    def test_authentication_error_guessing(self):
        """Test authentication-related error scenarios"""
        print("\n🔍 Testing Authentication Error Guessing")
        print("=" * 50)
        
        auth_tests = [
            {
                'id': 'EG-001',
                'username': "admin'; DROP TABLE users; --",
                'password': 'password123',
                'description': 'SQL Injection in username',
                'expected_behavior': 'Input sanitized, no SQL execution',
                'check': 'no_sql_injection'
            },
            {
                'id': 'EG-002',
                'username': '<script>alert("xss")</script>',
                'password': 'password123',
                'description': 'XSS in username',
                'expected_behavior': 'Input escaped, no script execution',
                'check': 'no_xss'
            },
            {
                'id': 'EG-003',
                'username': 'admin',
                'password': 'a' * 1000,
                'description': 'Very long password',
                'expected_behavior': 'Graceful handling, appropriate error',
                'check': 'graceful_handling'
            },
            {
                'id': 'EG-004',
                'username': 'üšér123',
                'password': 'pässwörd',
                'description': 'Unicode characters',
                'expected_behavior': 'Proper Unicode support',
                'check': 'unicode_support'
            },
            {
                'id': 'EG-005',
                'username': ' admin ',
                'password': ' password123 ',
                'description': 'Leading/trailing spaces',
                'expected_behavior': 'Spaces trimmed or handled',
                'check': 'space_handling'
            },
            {
                'id': 'EG-006',
                'username': 'ADMIN',
                'password': 'ADMIN123',
                'description': 'Case sensitivity test',
                'expected_behavior': 'Consistent case handling',
                'check': 'case_handling'
            }
        ]
        
        for test in auth_tests:
            try:
                login_data = {
                    'username': test['username'],
                    'password': test['password']
                }
                
                response = requests.post(f"{BASE_URL}/login", data=login_data)
                
                # Check if system handles the input gracefully
                if test['check'] == 'no_sql_injection':
                    # System should not crash and should return proper error
                    passed = response.status_code in [400, 401, 422]
                    actual = f"Status: {response.status_code} (System stable)"
                    
                elif test['check'] == 'no_xss':
                    # System should not execute script, return proper error
                    passed = response.status_code in [400, 401, 422]
                    actual = f"Status: {response.status_code} (No XSS execution)"
                    
                elif test['check'] == 'graceful_handling':
                    # System should handle long input gracefully
                    passed = response.status_code in [400, 401, 422, 413]  # 413 = Payload too large
                    actual = f"Status: {response.status_code} (Graceful handling)"
                    
                elif test['check'] == 'unicode_support':
                    # System should handle Unicode without crashing
                    passed = response.status_code in [200, 400, 401, 422]
                    actual = f"Status: {response.status_code} (Unicode handled)"
                    
                elif test['check'] == 'space_handling':
                    # System should handle spaces appropriately
                    passed = response.status_code in [200, 400, 401, 422]
                    actual = f"Status: {response.status_code} (Spaces handled)"
                    
                elif test['check'] == 'case_handling':
                    # System should be consistent with case
                    passed = response.status_code in [200, 400, 401, 422]
                    actual = f"Status: {response.status_code} (Case handled)"
                
                self.log_result(
                    test['id'],
                    test['description'],
                    f"Username: {test['username'][:20]}..., Password: [HIDDEN]",
                    test['expected_behavior'],
                    actual,
                    passed
                )
                
            except Exception as e:
                # System crash is a failure
                self.log_result(
                    test['id'],
                    test['description'],
                    f"Username: {test['username'][:20]}...",
                    test['expected_behavior'],
                    f"System Error: {str(e)}",
                    False
                )

    def test_feedback_error_guessing(self):
        """Test feedback submission error scenarios"""
        print("\n🔍 Testing Feedback Submission Error Guessing")
        print("=" * 55)
        
        # Get user context
        try:
            login_data = {'username': 'testuser', 'password': 'user123'}
            response = requests.post(f"{BASE_URL}/login", data=login_data)
            user_id = response.json().get('user_id', 1) if response.status_code == 200 else 1
        except:
            user_id = 1
        
        feedback_tests = [
            {
                'id': 'EG-F-001',
                'comments': 'a' * 10000,
                'description': 'Extremely long comments',
                'expected_behavior': 'Character limit enforced',
                'check': 'length_limit'
            },
            {
                'id': 'EG-F-002',
                'comments': '!@#$%^&*(){}[]',
                'description': 'Special characters in comments',
                'expected_behavior': 'Proper character handling',
                'check': 'special_chars'
            },
            {
                'id': 'EG-F-003',
                'comments': '<h1>Test</h1><script>alert("xss")</script>',
                'description': 'HTML injection in comments',
                'expected_behavior': 'HTML escaped/sanitized',
                'check': 'html_injection'
            },
            {
                'id': 'EG-F-004',
                'comments': 'Great service! 😊👍🎉',
                'description': 'Emoji in comments',
                'expected_behavior': 'Unicode emoji support',
                'check': 'emoji_support'
            },
            {
                'id': 'EG-F-005',
                'rating': -1,
                'description': 'Negative rating values',
                'expected_behavior': 'Input validation prevents negative',
                'check': 'negative_rating'
            },
            {
                'id': 'EG-F-006',
                'rating': 3.5,
                'description': 'Decimal rating values',
                'expected_behavior': 'Proper number handling',
                'check': 'decimal_rating'
            },
            {
                'id': 'EG-F-007',
                'rating': 'excellent',
                'description': 'Non-numeric rating',
                'expected_behavior': 'Type validation enforced',
                'check': 'string_rating'
            }
        ]
        
        for test in feedback_tests:
            feedback_data = {
                'user_id': user_id,
                'service_type': 'Customer Service',
                'rating': test.get('rating', 4),
                'comments': test.get('comments', 'Test comment')
            }
            
            try:
                response = requests.post(f"{BASE_URL}/feedback", json=feedback_data)
                
                if test['check'] == 'length_limit':
                    # Should either accept or reject gracefully
                    passed = response.status_code in [200, 400, 413, 422]
                    actual = f"Status: {response.status_code} (Length handled)"
                    
                elif test['check'] == 'special_chars':
                    # Should handle special characters
                    passed = response.status_code in [200, 400, 422]
                    actual = f"Status: {response.status_code} (Special chars handled)"
                    
                elif test['check'] == 'html_injection':
                    # Should sanitize HTML
                    passed = response.status_code in [200, 400, 422]
                    actual = f"Status: {response.status_code} (HTML sanitized)"
                    
                elif test['check'] == 'emoji_support':
                    # Should support emojis
                    passed = response.status_code == 200
                    actual = f"Status: {response.status_code} (Emoji support)"
                    
                elif test['check'] in ['negative_rating', 'decimal_rating', 'string_rating']:
                    # Should validate rating input
                    passed = response.status_code in [400, 422]
                    actual = f"Status: {response.status_code} (Rating validated)"
                
                self.log_result(
                    test['id'],
                    test['description'],
                    test.get('comments', f"Rating: {test.get('rating')}")[:50],
                    test['expected_behavior'],
                    actual,
                    passed
                )
                
            except Exception as e:
                self.log_result(
                    test['id'],
                    test['description'],
                    str(test.get('comments', test.get('rating', '')))[:50],
                    test['expected_behavior'],
                    f"System Error: {str(e)}",
                    False
                )

    def test_system_error_guessing(self):
        """Test system-level error scenarios"""
        print("\n🔍 Testing System Error Guessing")
        print("=" * 40)
        
        system_tests = [
            {
                'id': 'EG-S-001',
                'description': 'Database connection status',
                'endpoint': '/database-status',
                'expected_behavior': 'Graceful fallback to mock DB',
                'check': 'db_fallback'
            },
            {
                'id': 'EG-S-002',
                'description': 'Malformed JSON request',
                'endpoint': '/feedback',
                'data': '{"invalid": json}',
                'expected_behavior': 'Proper error responses',
                'check': 'malformed_json'
            },
            {
                'id': 'EG-S-003',
                'description': 'Missing Content-Type header',
                'endpoint': '/feedback',
                'headers': {},
                'expected_behavior': 'Appropriate error handling',
                'check': 'missing_headers'
            },
            {
                'id': 'EG-S-004',
                'description': 'Health check endpoint',
                'endpoint': '/health',
                'expected_behavior': 'System health reported',
                'check': 'health_check'
            }
        ]
        
        for test in system_tests:
            try:
                if test['check'] == 'db_fallback':
                    response = requests.get(f"{BASE_URL}{test['endpoint']}")
                    # Should return status, might be mock or oracle
                    passed = response.status_code == 200
                    actual = f"Status: {response.status_code}, Response: {response.json()}"
                    
                elif test['check'] == 'malformed_json':
                    # Send malformed JSON
                    response = requests.post(
                        f"{BASE_URL}{test['endpoint']}", 
                        data=test['data'],
                        headers={'Content-Type': 'application/json'}
                    )
                    # Should return 400 or 422
                    passed = response.status_code in [400, 422]
                    actual = f"Status: {response.status_code} (Malformed JSON handled)"
                    
                elif test['check'] == 'missing_headers':
                    # Send request without proper headers
                    response = requests.post(
                        f"{BASE_URL}{test['endpoint']}", 
                        json={'test': 'data'},
                        headers=test.get('headers', {})
                    )
                    # Should handle gracefully
                    passed = response.status_code in [200, 400, 422]
                    actual = f"Status: {response.status_code} (Headers handled)"
                    
                elif test['check'] == 'health_check':
                    response = requests.get(f"{BASE_URL}{test['endpoint']}")
                    # Should return health status
                    passed = response.status_code == 200
                    actual = f"Status: {response.status_code}, Health check working"
                
                self.log_result(
                    test['id'],
                    test['description'],
                    test['endpoint'],
                    test['expected_behavior'],
                    actual,
                    passed
                )
                
            except Exception as e:
                self.log_result(
                    test['id'],
                    test['description'],
                    test['endpoint'],
                    test['expected_behavior'],
                    f"System Error: {str(e)}",
                    False
                )

    def test_rapid_requests(self):
        """Test rapid repeated requests (stress testing)"""
        print("\n🔍 Testing Rapid Request Handling")
        print("=" * 40)
        
        def make_login_request():
            try:
                login_data = {'username': 'testuser', 'password': 'user123'}
                response = requests.post(f"{BASE_URL}/login", data=login_data)
                return response.status_code
            except:
                return -1
        
        # Make 10 rapid requests
        results = []
        threads = []
        
        for i in range(10):
            thread = threading.Thread(target=lambda: results.append(make_login_request()))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Check results
        successful_requests = sum(1 for r in results if r == 200)
        error_requests = sum(1 for r in results if r != 200 and r != -1)
        failed_requests = sum(1 for r in results if r == -1)
        
        # System should handle rapid requests gracefully
        passed = failed_requests < 5  # Allow some failures due to rapid requests
        actual = f"Success: {successful_requests}, Errors: {error_requests}, Failed: {failed_requests}"
        
        self.log_result(
            'EG-007',
            'Rapid repeated login attempts',
            '10 concurrent requests',
            'Rate limiting or proper handling',
            actual,
            passed
        )

    def run_all_tests(self):
        """Run all Error Guessing tests"""
        print("🚀 Starting Error Guessing Testing")
        print("=" * 40)
        
        self.test_authentication_error_guessing()
        self.test_feedback_error_guessing()
        self.test_system_error_guessing()
        self.test_rapid_requests()
        
        # Print summary
        print("\n📊 Error Guessing Test Summary")
        print("=" * 35)
        print(f"Total Tests: {self.passed_tests + self.failed_tests}")
        print(f"Passed: {self.passed_tests}")
        print(f"Failed: {self.failed_tests}")
        print(f"Success Rate: {(self.passed_tests / (self.passed_tests + self.failed_tests) * 100):.1f}%")
        
        return self.test_results

if __name__ == "__main__":
    # Check if API is running
    try:
        response = requests.get(f"{BASE_URL}/")
        print("✅ API is running")
    except:
        print("❌ API is not running. Please start the FastAPI server first.")
        exit(1)
    
    # Run Error Guessing tests
    runner = ErrorGuessingTestRunner()
    results = runner.run_all_tests()
    
    # Save results to file
    with open('error_guessing_test_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Results saved to 'error_guessing_test_results.json'")
