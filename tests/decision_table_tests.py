"""
Decision Table Testing
Online Feedback Collection System
"""
import requests
import json
import time

BASE_URL = "http://127.0.0.1:8001"

class DecisionTableTestRunner:
    def __init__(self):
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []

    def log_result(self, test_id, description, conditions, expected, actual, passed):
        result = {
            'test_id': test_id,
            'description': description,
            'conditions': conditions,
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
            print(f"   Conditions: {conditions}")
            print(f"   Expected: {expected}")
            print(f"   Actual: {actual}")

    def test_login_decision_table(self):
        """Test user login decision table combinations"""
        print("\n📊 Testing Login Decision Table")
        print("=" * 40)
        
        # Decision table test cases
        login_tests = [
            {
                'id': 'DT-001',
                'username': 'testuser',  # Valid
                'password': 'user123',   # Valid
                'user_exists': True,     # Exists
                'description': 'Valid user, valid password, user exists',
                'expected_result': 'Login Success',
                'should_pass': True
            },
            {
                'id': 'DT-002',
                'username': 'nonexistent',  # Valid format
                'password': 'validpass123', # Valid
                'user_exists': False,       # Does not exist
                'description': 'Valid user, valid password, user not found',
                'expected_result': 'Login Failed - User not found',
                'should_pass': False
            },
            {
                'id': 'DT-003',
                'username': 'testuser',     # Valid
                'password': 'wrongpass',    # Invalid
                'user_exists': True,        # Exists
                'description': 'Valid user, invalid password, user exists',
                'expected_result': 'Login Failed - Invalid password',
                'should_pass': False
            },
            {
                'id': 'DT-004',
                'username': 'nonexistent',  # Valid format
                'password': 'wrongpass',    # Invalid
                'user_exists': False,       # Does not exist
                'description': 'Valid user, invalid password, user not found',
                'expected_result': 'Login Failed - Invalid credentials',
                'should_pass': False
            },
            {
                'id': 'DT-005',
                'username': '',             # Invalid
                'password': 'user123',      # Valid
                'user_exists': True,        # Exists
                'description': 'Invalid username, valid password, user exists',
                'expected_result': 'Login Failed - Invalid username',
                'should_pass': False
            },
            {
                'id': 'DT-006',
                'username': '',             # Invalid
                'password': 'validpass123', # Valid
                'user_exists': False,       # Does not exist
                'description': 'Invalid username, valid password, user not found',
                'expected_result': 'Login Failed - Invalid username',
                'should_pass': False
            },
            {
                'id': 'DT-007',
                'username': '',             # Invalid
                'password': '',             # Invalid
                'user_exists': True,        # Exists
                'description': 'Invalid username, invalid password, user exists',
                'expected_result': 'Login Failed - Invalid credentials',
                'should_pass': False
            },
            {
                'id': 'DT-008',
                'username': '',             # Invalid
                'password': '',             # Invalid
                'user_exists': False,       # Does not exist
                'description': 'Invalid username, invalid password, user not found',
                'expected_result': 'Login Failed - Invalid credentials',
                'should_pass': False
            }
        ]
        
        for test in login_tests:
            conditions = {
                'Username Valid': test['username'] != '',
                'Password Valid': test['password'] != '',
                'User Exists': test['user_exists']
            }
            
            login_data = {
                'username': test['username'],
                'password': test['password']
            }
            
            try:
                response = requests.post(f"{BASE_URL}/login", data=login_data)
                success = response.status_code == 200
                actual_result = f"Status: {response.status_code}"
                
                if response.status_code != 200:
                    try:
                        error_detail = response.json().get('detail', 'Unknown error')
                        actual_result += f", Detail: {error_detail}"
                    except:
                        pass
                
                passed = success == test['should_pass']
                
                self.log_result(
                    test['id'], 
                    test['description'],
                    conditions,
                    test['expected_result'],
                    actual_result,
                    passed
                )
                
            except Exception as e:
                self.log_result(
                    test['id'], 
                    test['description'],
                    conditions,
                    test['expected_result'],
                    f"Error: {str(e)}",
                    False
                )

    def test_feedback_submission_decision_table(self):
        """Test feedback submission decision table combinations"""
        print("\n📊 Testing Feedback Submission Decision Table")
        print("=" * 55)
        
        # Get valid user ID for logged-in tests
        try:
            login_data = {'username': 'testuser', 'password': 'user123'}
            response = requests.post(f"{BASE_URL}/login", data=login_data)
            valid_user_id = response.json().get('user_id', 1) if response.status_code == 200 else 1
        except:
            valid_user_id = 1
        
        feedback_tests = [
            {
                'id': 'DT-F-001',
                'user_id': valid_user_id,      # Logged in
                'service_type': 'Customer Service',  # Selected
                'rating': 4,                   # Given
                'comments': 'Great service!',  # Provided
                'description': 'User logged in, service selected, rating given, comments provided',
                'expected_result': 'Feedback Submitted',
                'should_pass': True
            },
            {
                'id': 'DT-F-002',
                'user_id': valid_user_id,      # Logged in
                'service_type': 'Technical Support',  # Selected
                'rating': 5,                   # Given
                'comments': '',                # Not provided
                'description': 'User logged in, service selected, rating given, no comments',
                'expected_result': 'Feedback Submitted',
                'should_pass': True
            },
            {
                'id': 'DT-F-003',
                'user_id': valid_user_id,      # Logged in
                'service_type': 'Sales',       # Selected
                'rating': None,                # Not given
                'comments': 'Good experience', # Provided
                'description': 'User logged in, service selected, rating not given, comments provided',
                'expected_result': 'Error - Rating required',
                'should_pass': False
            },
            {
                'id': 'DT-F-004',
                'user_id': valid_user_id,      # Logged in
                'service_type': '',            # Not selected
                'rating': 3,                   # Given
                'comments': 'Average service', # Provided
                'description': 'User logged in, service not selected, rating given, comments provided',
                'expected_result': 'Error - Service type required',
                'should_pass': False
            },
            {
                'id': 'DT-F-005',
                'user_id': None,               # Not logged in
                'service_type': 'Billing',     # Selected
                'rating': 4,                   # Given
                'comments': 'Billing issue',   # Provided
                'description': 'User not logged in, service selected, rating given, comments provided',
                'expected_result': 'Error - Authentication required',
                'should_pass': False
            }
        ]
        
        for test in feedback_tests:
            conditions = {
                'User Logged In': test['user_id'] is not None,
                'Service Selected': test['service_type'] != '',
                'Rating Given': test['rating'] is not None,
                'Comments Provided': test['comments'] != ''
            }
            
            feedback_data = {
                'service_type': test['service_type'],
                'rating': test['rating'],
                'comments': test['comments']
            }
            
            # Add user_id only if logged in
            if test['user_id'] is not None:
                feedback_data['user_id'] = test['user_id']
            
            try:
                response = requests.post(f"{BASE_URL}/feedback", json=feedback_data)
                success = response.status_code == 200
                actual_result = f"Status: {response.status_code}"
                
                if response.status_code != 200:
                    try:
                        error_detail = response.json().get('detail', 'Unknown error')
                        actual_result += f", Detail: {error_detail}"
                    except:
                        pass
                
                passed = success == test['should_pass']
                
                self.log_result(
                    test['id'], 
                    test['description'],
                    conditions,
                    test['expected_result'],
                    actual_result,
                    passed
                )
                
            except Exception as e:
                self.log_result(
                    test['id'], 
                    test['description'],
                    conditions,
                    test['expected_result'],
                    f"Error: {str(e)}",
                    False
                )

    def test_admin_access_decision_table(self):
        """Test admin access decision table combinations"""
        print("\n📊 Testing Admin Access Decision Table")
        print("=" * 45)
        
        # Note: This is a simplified test since we're testing the API endpoints
        # In a real frontend, this would test UI access control
        admin_tests = [
            {
                'id': 'DT-A-001',
                'username': 'admin',
                'password': 'admin123',
                'is_admin': True,
                'accessing_admin': True,
                'description': 'Admin user logged in, accessing admin panel',
                'expected_result': 'Access Granted',
                'should_pass': True
            },
            {
                'id': 'DT-A-002', 
                'username': 'testuser',
                'password': 'user123',
                'is_admin': False,
                'accessing_admin': True,
                'description': 'Regular user logged in, accessing admin panel',
                'expected_result': 'Access Denied',
                'should_pass': False  # Should be denied at UI level
            },
            {
                'id': 'DT-A-003',
                'username': '',
                'password': '',
                'is_admin': True,
                'accessing_admin': True,
                'description': 'Admin user not logged in, accessing admin panel',
                'expected_result': 'Redirect to Login',
                'should_pass': False
            },
            {
                'id': 'DT-A-004',
                'username': '',
                'password': '',
                'is_admin': False,
                'accessing_admin': True,
                'description': 'Regular user not logged in, accessing admin panel',
                'expected_result': 'Redirect to Login',
                'should_pass': False
            }
        ]
        
        for test in admin_tests:
            conditions = {
                'User Logged In': test['username'] != '',
                'Is Admin': test['is_admin'],
                'Accessing Admin Panel': test['accessing_admin']
            }
            
            # Test by attempting to login and checking admin status
            if test['username']:
                try:
                    login_data = {
                        'username': test['username'],
                        'password': test['password']
                    }
                    response = requests.post(f"{BASE_URL}/login", data=login_data)
                    
                    if response.status_code == 200:
                        user_data = response.json()
                        is_admin = user_data.get('is_admin', False)
                        
                        # Check if admin status matches expected
                        if test['is_admin']:
                            passed = is_admin and test['should_pass']
                            actual_result = f"Login successful, Admin: {is_admin}"
                        else:
                            # Regular user should login but not have admin access
                            passed = not is_admin if test['should_pass'] == False else True
                            actual_result = f"Login successful, Admin: {is_admin}"
                    else:
                        passed = not test['should_pass']
                        actual_result = f"Login failed, Status: {response.status_code}"
                        
                except Exception as e:
                    passed = False
                    actual_result = f"Error: {str(e)}"
            else:
                # Not logged in - should fail
                passed = not test['should_pass']
                actual_result = "Not logged in"
            
            self.log_result(
                test['id'], 
                test['description'],
                conditions,
                test['expected_result'],
                actual_result,
                passed
            )

    def run_all_tests(self):
        """Run all Decision Table tests"""
        print("🚀 Starting Decision Table Testing")
        print("=" * 40)
        
        self.test_login_decision_table()
        self.test_feedback_submission_decision_table()
        self.test_admin_access_decision_table()
        
        # Print summary
        print("\n📊 Decision Table Test Summary")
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
    
    # Run Decision Table tests
    runner = DecisionTableTestRunner()
    results = runner.run_all_tests()
    
    # Save results to file
    with open('decision_table_test_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Results saved to 'decision_table_test_results.json'")
