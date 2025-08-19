"""
Boundary Value Analysis (BVA) Test Cases
Online Feedback Collection System
"""
import requests
import json

# API Base URL
BASE_URL = "http://127.0.0.1:8001"

class BVATestRunner:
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

    def test_rating_boundaries(self):
        """Test rating system boundaries (1-5 scale)"""
        print("\n🎯 Testing Rating Boundaries (BVA)")
        print("=" * 50)
        
        # First, login to get user context
        login_data = {
            'username': 'testuser',
            'password': 'user123'
        }
        
        try:
            # Login
            response = requests.post(f"{BASE_URL}/login", data=login_data)
            if response.status_code == 200:
                user_data = response.json()
                user_id = user_data.get('user_id', 1)
            else:
                user_id = 1  # Fallback
        except:
            user_id = 1  # Fallback
        
        # Test cases for rating boundaries
        rating_tests = [
            # Below minimum boundary
            {
                'id': 'BVA-001',
                'rating': 0,
                'description': 'Rating = 0 (below minimum)',
                'should_pass': False
            },
            # Minimum boundary
            {
                'id': 'BVA-002', 
                'rating': 1,
                'description': 'Rating = 1 (minimum boundary)',
                'should_pass': True
            },
            # Minimum boundary + 1
            {
                'id': 'BVA-003',
                'rating': 2, 
                'description': 'Rating = 2 (minimum + 1)',
                'should_pass': True
            },
            # Maximum boundary - 1
            {
                'id': 'BVA-004',
                'rating': 4,
                'description': 'Rating = 4 (maximum - 1)', 
                'should_pass': True
            },
            # Maximum boundary
            {
                'id': 'BVA-005',
                'rating': 5,
                'description': 'Rating = 5 (maximum boundary)',
                'should_pass': True
            },
            # Above maximum boundary
            {
                'id': 'BVA-006',
                'rating': 6,
                'description': 'Rating = 6 (above maximum)',
                'should_pass': False
            }
        ]
        
        for test in rating_tests:
            feedback_data = {
                'user_id': user_id,
                'service_type': 'Customer Service',
                'rating': test['rating'],
                'comments': f"Test feedback for rating {test['rating']}"
            }
            
            try:
                response = requests.post(f"{BASE_URL}/feedback", json=feedback_data)
                success = response.status_code == 200
                
                if test['should_pass']:
                    expected = "Success: Feedback submitted"
                    actual = f"Status: {response.status_code}"
                    passed = success
                else:
                    expected = "Error: Invalid rating"
                    actual = f"Status: {response.status_code}"
                    passed = not success
                    
                self.log_result(test['id'], test['description'], expected, actual, passed)
                
            except Exception as e:
                self.log_result(test['id'], test['description'], 
                              "API Response", f"Error: {str(e)}", False)

    def test_username_length_boundaries(self):
        """Test username length boundaries (3-50 characters)"""
        print("\n🎯 Testing Username Length Boundaries (BVA)")
        print("=" * 50)
        
        username_tests = [
            # Below minimum boundary
            {
                'id': 'BVA-007',
                'username': 'ab',
                'description': 'Username 2 chars (below minimum)',
                'should_pass': False
            },
            # Minimum boundary
            {
                'id': 'BVA-008',
                'username': 'abc',
                'description': 'Username 3 chars (minimum)',
                'should_pass': True
            },
            # Minimum boundary + 1
            {
                'id': 'BVA-009',
                'username': 'abcd',
                'description': 'Username 4 chars (minimum + 1)',
                'should_pass': True
            },
            # Maximum boundary - 1
            {
                'id': 'BVA-010',
                'username': 'a' * 49,
                'description': 'Username 49 chars (maximum - 1)',
                'should_pass': True
            },
            # Maximum boundary
            {
                'id': 'BVA-011',
                'username': 'a' * 50,
                'description': 'Username 50 chars (maximum)',
                'should_pass': True
            },
            # Above maximum boundary
            {
                'id': 'BVA-012',
                'username': 'a' * 51,
                'description': 'Username 51 chars (above maximum)',
                'should_pass': False
            }
        ]
        
        for i, test in enumerate(username_tests):
            registration_data = {
                'username': test['username'],
                'email': f'testuser{i}@example.com',
                'password': 'password123'
            }
            
            try:
                response = requests.post(f"{BASE_URL}/register", json=registration_data)
                success = response.status_code == 200
                
                if test['should_pass']:
                    expected = "Success: User registered"
                    actual = f"Status: {response.status_code}"
                    passed = success
                else:
                    expected = "Error: Invalid username length"
                    actual = f"Status: {response.status_code}"
                    passed = not success
                    
                self.log_result(test['id'], test['description'], expected, actual, passed)
                
            except Exception as e:
                self.log_result(test['id'], test['description'], 
                              "API Response", f"Error: {str(e)}", False)

    def test_password_length_boundaries(self):
        """Test password length boundaries (6+ characters)"""
        print("\n🎯 Testing Password Length Boundaries (BVA)")
        print("=" * 50)
        
        password_tests = [
            # Below minimum boundary
            {
                'id': 'BVA-013',
                'password': 'pass1',
                'description': 'Password 5 chars (below minimum)',
                'should_pass': False
            },
            # Minimum boundary
            {
                'id': 'BVA-014',
                'password': 'pass12',
                'description': 'Password 6 chars (minimum)',
                'should_pass': True
            },
            # Minimum boundary + 1
            {
                'id': 'BVA-015',
                'password': 'pass123',
                'description': 'Password 7 chars (minimum + 1)',
                'should_pass': True
            }
        ]
        
        for i, test in enumerate(password_tests):
            registration_data = {
                'username': f'testpass{i}',
                'email': f'testpass{i}@example.com',
                'password': test['password']
            }
            
            try:
                response = requests.post(f"{BASE_URL}/register", json=registration_data)
                success = response.status_code == 200
                
                if test['should_pass']:
                    expected = "Success: User registered"
                    actual = f"Status: {response.status_code}"
                    passed = success
                else:
                    expected = "Error: Password too short"
                    actual = f"Status: {response.status_code}"
                    passed = not success
                    
                self.log_result(test['id'], test['description'], expected, actual, passed)
                
            except Exception as e:
                self.log_result(test['id'], test['description'], 
                              "API Response", f"Error: {str(e)}", False)

    def run_all_tests(self):
        """Run all BVA tests"""
        print("🚀 Starting Boundary Value Analysis (BVA) Tests")
        print("=" * 60)
        
        self.test_rating_boundaries()
        self.test_username_length_boundaries()
        self.test_password_length_boundaries()
        
        # Print summary
        print("\n📊 BVA Test Summary")
        print("=" * 30)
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
    
    # Run BVA tests
    runner = BVATestRunner()
    results = runner.run_all_tests()
    
    # Save results to file
    with open('bva_test_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Results saved to 'bva_test_results.json'")
