"""
Fixed Boundary Value Analysis Testing
Online Feedback Collection System
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8002"

class BVATestRunner:
    def __init__(self):
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []

    def log_result(self, test_id, description, input_data, expected, actual, passed):
        result = {
            'test_id': test_id,
            'description': description,
            'input_data': str(input_data),
            'expected': expected,
            'actual': actual,
            'status': 'PASS' if passed else 'FAIL'
        }
        self.test_results.append(result)
        
        if passed:
            self.passed_tests += 1
            print(f"[PASS] {test_id}: {description}")
        else:
            self.failed_tests += 1
            print(f"[FAIL] {test_id}: {description}")
            print(f"       Expected: {expected}")
            print(f"       Actual: {actual}")

    def test_rating_boundaries(self):
        """Test rating field boundary values (1-5 scale)"""
        print("\nTesting Rating Boundaries")
        print("=" * 30)
        
        rating_tests = [
            {'rating': 0, 'expected_status': 422, 'test_id': 'BVA-R-001', 'desc': 'Below minimum (0)'},
            {'rating': 1, 'expected_status': 200, 'test_id': 'BVA-R-002', 'desc': 'Minimum valid (1)'},
            {'rating': 2, 'expected_status': 200, 'test_id': 'BVA-R-003', 'desc': 'Minimum+1 (2)'},
            {'rating': 4, 'expected_status': 200, 'test_id': 'BVA-R-004', 'desc': 'Maximum-1 (4)'},
            {'rating': 5, 'expected_status': 200, 'test_id': 'BVA-R-005', 'desc': 'Maximum valid (5)'},
            {'rating': 6, 'expected_status': 422, 'test_id': 'BVA-R-006', 'desc': 'Above maximum (6)'},
            {'rating': -1, 'expected_status': 422, 'test_id': 'BVA-R-007', 'desc': 'Negative value (-1)'},
            {'rating': 3.5, 'expected_status': 200, 'test_id': 'BVA-R-008', 'desc': 'Decimal value (3.5)'},
        ]
        
        for test in rating_tests:
            feedback_data = {
                'user_id': 2,
                'service_type': 'Customer Service',
                'rating': test['rating'],
                'comments': 'Test feedback for rating boundary'
            }
            
            try:
                response = requests.post(f"{BASE_URL}/feedback", json=feedback_data)
                passed = response.status_code == test['expected_status']
                
                self.log_result(
                    test['test_id'],
                    test['desc'],
                    f"Rating: {test['rating']}",
                    f"Status: {test['expected_status']}",
                    f"Status: {response.status_code}",
                    passed
                )
            except Exception as e:
                self.log_result(
                    test['test_id'],
                    test['desc'],
                    f"Rating: {test['rating']}",
                    f"Status: {test['expected_status']}",
                    f"Error: {str(e)}",
                    False
                )

    def test_username_length_boundaries(self):
        """Test username length boundaries (3-50 characters)"""
        print("\nTesting Username Length Boundaries")
        print("=" * 35)
        
        username_tests = [
            {'username': 'ab', 'expected_status': 422, 'test_id': 'BVA-U-001', 'desc': 'Below minimum (2 chars)'},
            {'username': 'abc', 'expected_status': 200, 'test_id': 'BVA-U-002', 'desc': 'Minimum valid (3 chars)'},
            {'username': 'abcd', 'expected_status': 200, 'test_id': 'BVA-U-003', 'desc': 'Minimum+1 (4 chars)'},
            {'username': 'a' * 49, 'expected_status': 200, 'test_id': 'BVA-U-004', 'desc': 'Maximum-1 (49 chars)'},
            {'username': 'a' * 50, 'expected_status': 200, 'test_id': 'BVA-U-005', 'desc': 'Maximum valid (50 chars)'},
            {'username': 'a' * 51, 'expected_status': 422, 'test_id': 'BVA-U-006', 'desc': 'Above maximum (51 chars)'},
            {'username': '', 'expected_status': 422, 'test_id': 'BVA-U-007', 'desc': 'Empty string (0 chars)'},
        ]
        
        for test in username_tests:
            register_data = {
                'username': test['username'],
                'password': 'password123',
                'email': 'test@example.com'
            }
            
            try:
                # Use a unique email for each test to avoid conflicts
                register_data['email'] = f"test{test['test_id']}@example.com"
                response = requests.post(f"{BASE_URL}/register", data=register_data)
                passed = response.status_code == test['expected_status']
                
                self.log_result(
                    test['test_id'],
                    test['desc'],
                    f"Username length: {len(test['username'])}",
                    f"Status: {test['expected_status']}",
                    f"Status: {response.status_code}",
                    passed
                )
            except Exception as e:
                self.log_result(
                    test['test_id'],
                    test['desc'],
                    f"Username length: {len(test['username'])}",
                    f"Status: {test['expected_status']}",
                    f"Error: {str(e)}",
                    False
                )

    def test_password_length_boundaries(self):
        """Test password length boundaries (minimum 6 characters)"""
        print("\nTesting Password Length Boundaries")
        print("=" * 35)
        
        password_tests = [
            {'password': '12345', 'expected_status': 422, 'test_id': 'BVA-P-001', 'desc': 'Below minimum (5 chars)'},
            {'password': '123456', 'expected_status': 200, 'test_id': 'BVA-P-002', 'desc': 'Minimum valid (6 chars)'},
            {'password': '1234567', 'expected_status': 200, 'test_id': 'BVA-P-003', 'desc': 'Minimum+1 (7 chars)'},
            {'password': '', 'expected_status': 422, 'test_id': 'BVA-P-004', 'desc': 'Empty password (0 chars)'},
            {'password': 'a' * 100, 'expected_status': 200, 'test_id': 'BVA-P-005', 'desc': 'Very long password (100 chars)'},
        ]
        
        for test in password_tests:
            register_data = {
                'username': f'user_{test["test_id"]}',
                'password': test['password'],
                'email': f'test_{test["test_id"]}@example.com'
            }
            
            try:
                response = requests.post(f"{BASE_URL}/register", data=register_data)
                passed = response.status_code == test['expected_status']
                
                self.log_result(
                    test['test_id'],
                    test['desc'],
                    f"Password length: {len(test['password'])}",
                    f"Status: {test['expected_status']}",
                    f"Status: {response.status_code}",
                    passed
                )
            except Exception as e:
                self.log_result(
                    test['test_id'],
                    test['desc'],
                    f"Password length: {len(test['password'])}",
                    f"Status: {test['expected_status']}",
                    f"Error: {str(e)}",
                    False
                )

    def run_all_tests(self):
        """Run all BVA tests"""
        print("Boundary Value Analysis Testing")
        print("=" * 35)
        
        self.test_rating_boundaries()
        self.test_username_length_boundaries()
        self.test_password_length_boundaries()
        
        # Print summary
        print("\nBVA Test Summary")
        print("=" * 20)
        print(f"Total Tests: {self.passed_tests + self.failed_tests}")
        print(f"Passed: {self.passed_tests}")
        print(f"Failed: {self.failed_tests}")
        print(f"Success Rate: {(self.passed_tests / (self.passed_tests + self.failed_tests) * 100):.1f}%")
        
        return self.test_results

if __name__ == "__main__":
    # Check if API is running
    try:
        response = requests.get(f"{BASE_URL}/")
        print("API is running")
    except:
        print("API is not running. Please start the FastAPI server first.")
        exit(1)
    
    # Run BVA tests
    runner = BVATestRunner()
    results = runner.run_all_tests()
    
    # Save results to file
    with open('bva_test_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nResults saved to 'bva_test_results.json'")
