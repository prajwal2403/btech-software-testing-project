"""
Equivalence Class Testing
Online Feedback Collection System
"""
import requests
import json
import re

BASE_URL = "http://127.0.0.1:8001"

class EquivalenceClassTestRunner:
    def __init__(self):
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []

    def log_result(self, test_id, description, expected, actual, passed):
        result = {
            'test_id': test_id,
            'description': description,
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

    def test_email_validation_classes(self):
        """Test email validation equivalence classes"""
        print("\n⚖️ Testing Email Validation Equivalence Classes")
        print("=" * 55)
        
        # Valid Equivalence Classes
        valid_email_tests = [
            {
                'id': 'EC-V-001',
                'email': 'user@example.com',
                'description': 'Valid email format',
                'should_pass': True
            },
            {
                'id': 'EC-V-002',
                'email': 'user@mail.example.com',
                'description': 'Valid email with subdomain',
                'should_pass': True
            },
            {
                'id': 'EC-V-003',
                'email': 'user123@example.com',
                'description': 'Valid email with numbers',
                'should_pass': True
            },
            {
                'id': 'EC-V-004',
                'email': 'first.last@example.com',
                'description': 'Valid email with dots',
                'should_pass': True
            }
        ]
        
        # Invalid Equivalence Classes
        invalid_email_tests = [
            {
                'id': 'EC-I-001',
                'email': 'userexample.com',
                'description': 'Missing @ symbol',
                'should_pass': False
            },
            {
                'id': 'EC-I-002',
                'email': 'user@',
                'description': 'Missing domain',
                'should_pass': False
            },
            {
                'id': 'EC-I-003',
                'email': '@example.com',
                'description': 'Missing local part',
                'should_pass': False
            },
            {
                'id': 'EC-I-004',
                'email': 'user@@example.com',
                'description': 'Multiple @ symbols',
                'should_pass': False
            },
            {
                'id': 'EC-I-005',
                'email': '',
                'description': 'Empty email',
                'should_pass': False
            }
        ]
        
        all_email_tests = valid_email_tests + invalid_email_tests
        
        for i, test in enumerate(all_email_tests):
            registration_data = {
                'username': f'testuser{i}',
                'email': test['email'],
                'password': 'password123'
            }
            
            try:
                response = requests.post(f"{BASE_URL}/register", json=registration_data)
                success = response.status_code == 200
                
                if test['should_pass']:
                    expected = "Success: Valid email accepted"
                    actual = f"Status: {response.status_code}"
                    passed = success
                else:
                    expected = "Error: Invalid email rejected"
                    actual = f"Status: {response.status_code}"
                    passed = not success
                    
                self.log_result(test['id'], test['description'], expected, actual, passed)
                
            except Exception as e:
                self.log_result(test['id'], test['description'], 
                              "API Response", f"Error: {str(e)}", False)

    def test_service_type_classes(self):
        """Test service type equivalence classes"""
        print("\n⚖️ Testing Service Type Equivalence Classes")
        print("=" * 50)
        
        # Get user context for feedback submission
        try:
            login_data = {'username': 'testuser', 'password': 'user123'}
            response = requests.post(f"{BASE_URL}/login", data=login_data)
            user_id = response.json().get('user_id', 1) if response.status_code == 200 else 1
        except:
            user_id = 1
        
        # Valid Service Type Classes
        valid_service_tests = [
            {
                'id': 'EC-S-001',
                'service_type': 'Customer Service',
                'description': 'Valid: Customer Service',
                'should_pass': True
            },
            {
                'id': 'EC-S-002',
                'service_type': 'Technical Support',
                'description': 'Valid: Technical Support',
                'should_pass': True
            },
            {
                'id': 'EC-S-003',
                'service_type': 'Sales',
                'description': 'Valid: Sales',
                'should_pass': True
            },
            {
                'id': 'EC-S-004',
                'service_type': 'Billing',
                'description': 'Valid: Billing',
                'should_pass': True
            },
            {
                'id': 'EC-S-005',
                'service_type': 'Other',
                'description': 'Valid: Other',
                'should_pass': True
            }
        ]
        
        # Invalid Service Type Classes
        invalid_service_tests = [
            {
                'id': 'EC-S-I001',
                'service_type': '',
                'description': 'Invalid: Empty service type',
                'should_pass': False
            },
            {
                'id': 'EC-S-I002',
                'service_type': 'Invalid Service',
                'description': 'Invalid: Non-existent service type',
                'should_pass': False
            }
        ]
        
        all_service_tests = valid_service_tests + invalid_service_tests
        
        for test in all_service_tests:
            feedback_data = {
                'user_id': user_id,
                'service_type': test['service_type'],
                'rating': 4,
                'comments': f"Test feedback for {test['service_type']}"
            }
            
            try:
                response = requests.post(f"{BASE_URL}/feedback", json=feedback_data)
                success = response.status_code == 200
                
                if test['should_pass']:
                    expected = "Success: Valid service type accepted"
                    actual = f"Status: {response.status_code}"
                    passed = success
                else:
                    expected = "Error: Invalid service type rejected"
                    actual = f"Status: {response.status_code}"
                    passed = not success
                    
                self.log_result(test['id'], test['description'], expected, actual, passed)
                
            except Exception as e:
                self.log_result(test['id'], test['description'], 
                              "API Response", f"Error: {str(e)}", False)

    def test_input_validation_classes(self):
        """Test general input validation equivalence classes"""
        print("\n⚖️ Testing Input Validation Equivalence Classes")
        print("=" * 55)
        
        # Test special characters in comments
        comment_tests = [
            {
                'id': 'EC-C-001',
                'comments': 'Normal feedback comment',
                'description': 'Valid: Normal text',
                'should_pass': True
            },
            {
                'id': 'EC-C-002',
                'comments': 'Great service! 😊👍',
                'description': 'Valid: Text with emojis',
                'should_pass': True
            },
            {
                'id': 'EC-C-003',
                'comments': 'Service with special chars: @#$%^&*()',
                'description': 'Valid: Text with special characters',
                'should_pass': True
            },
            {
                'id': 'EC-C-004',
                'comments': '<script>alert("xss")</script>',
                'description': 'Security: Script injection attempt',
                'should_pass': True  # Should be sanitized, not rejected
            },
            {
                'id': 'EC-C-005',
                'comments': 'a' * 1000,
                'description': 'Edge: Very long comment',
                'should_pass': True  # Should handle gracefully
            }
        ]
        
        # Get user context
        try:
            login_data = {'username': 'testuser', 'password': 'user123'}
            response = requests.post(f"{BASE_URL}/login", data=login_data)
            user_id = response.json().get('user_id', 1) if response.status_code == 200 else 1
        except:
            user_id = 1
        
        for test in comment_tests:
            feedback_data = {
                'user_id': user_id,
                'service_type': 'Customer Service',
                'rating': 4,
                'comments': test['comments']
            }
            
            try:
                response = requests.post(f"{BASE_URL}/feedback", json=feedback_data)
                success = response.status_code == 200
                
                if test['should_pass']:
                    expected = "Success: Comment accepted"
                    actual = f"Status: {response.status_code}"
                    passed = success
                else:
                    expected = "Error: Comment rejected"
                    actual = f"Status: {response.status_code}"
                    passed = not success
                    
                self.log_result(test['id'], test['description'], expected, actual, passed)
                
            except Exception as e:
                self.log_result(test['id'], test['description'], 
                              "API Response", f"Error: {str(e)}", False)

    def run_all_tests(self):
        """Run all Equivalence Class tests"""
        print("🚀 Starting Equivalence Class Testing")
        print("=" * 45)
        
        self.test_email_validation_classes()
        self.test_service_type_classes()
        self.test_input_validation_classes()
        
        # Print summary
        print("\n📊 Equivalence Class Test Summary")
        print("=" * 40)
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
    
    # Run Equivalence Class tests
    runner = EquivalenceClassTestRunner()
    results = runner.run_all_tests()
    
    # Save results to file
    with open('equivalence_class_test_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Results saved to 'equivalence_class_test_results.json'")
