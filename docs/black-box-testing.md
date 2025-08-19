# Black-Box Testing for Online Feedback Collection System

## Overview

This document outlines the comprehensive Black-Box Testing strategy for the Online Feedback Collection System, implementing four key testing techniques:

1. **Boundary Value Analysis (BVA)**
2. **Equivalence Class Testing** 
3. **Decision Table Testing**
4. **Error Guessing**

---

## 1. 🎯 Boundary Value Analysis (BVA)

BVA focuses on testing values at the boundaries of input domains.

### Test Cases for Rating System (1-5 scale)

| Test Case ID | Input Value | Expected Result | Test Type |
|--------------|-------------|-----------------|-----------|
| BVA-001 | Rating = 0 | Error: Invalid rating | Below minimum boundary |
| BVA-002 | Rating = 1 | Success: Valid rating | Minimum boundary |
| BVA-003 | Rating = 2 | Success: Valid rating | Minimum boundary + 1 |
| BVA-004 | Rating = 4 | Success: Valid rating | Maximum boundary - 1 |
| BVA-005 | Rating = 5 | Success: Valid rating | Maximum boundary |
| BVA-006 | Rating = 6 | Error: Invalid rating | Above maximum boundary |

### Test Cases for Username Length (3-50 characters)

| Test Case ID | Input Length | Test Data | Expected Result | Test Type |
|--------------|--------------|-----------|-----------------|-----------|
| BVA-007 | 2 characters | "ab" | Error: Username too short | Below minimum |
| BVA-008 | 3 characters | "abc" | Success: Valid username | Minimum boundary |
| BVA-009 | 4 characters | "abcd" | Success: Valid username | Minimum + 1 |
| BVA-010 | 49 characters | "a"×49 | Success: Valid username | Maximum - 1 |
| BVA-011 | 50 characters | "a"×50 | Success: Valid username | Maximum boundary |
| BVA-012 | 51 characters | "a"×51 | Error: Username too long | Above maximum |

### Test Cases for Password Length (6+ characters)

| Test Case ID | Input Length | Test Data | Expected Result | Test Type |
|--------------|--------------|-----------|-----------------|-----------|
| BVA-013 | 5 characters | "pass1" | Error: Password too short | Below minimum |
| BVA-014 | 6 characters | "pass12" | Success: Valid password | Minimum boundary |
| BVA-015 | 7 characters | "pass123" | Success: Valid password | Minimum + 1 |

---

## 2. ⚖️ Equivalence Class Testing

Dividing input data into equivalence classes where all values should be treated similarly.

### User Registration - Email Validation

#### Valid Equivalence Classes:
| Class ID | Description | Test Data | Expected Result |
|----------|-------------|-----------|-----------------|
| EC-V-001 | Valid email format | "user@example.com" | Success |
| EC-V-002 | Valid email with subdomain | "user@mail.example.com" | Success |
| EC-V-003 | Valid email with numbers | "user123@example.com" | Success |
| EC-V-004 | Valid email with dots | "first.last@example.com" | Success |

#### Invalid Equivalence Classes:
| Class ID | Description | Test Data | Expected Result |
|----------|-------------|-----------|-----------------|
| EC-I-001 | Missing @ symbol | "userexample.com" | Error: Invalid email |
| EC-I-002 | Missing domain | "user@" | Error: Invalid email |
| EC-I-003 | Missing local part | "@example.com" | Error: Invalid email |
| EC-I-004 | Multiple @ symbols | "user@@example.com" | Error: Invalid email |
| EC-I-005 | Empty email | "" | Error: Email required |

### Service Type Selection

#### Valid Equivalence Classes:
| Class ID | Description | Test Data | Expected Result |
|----------|-------------|-----------|-----------------|
| EC-S-001 | Customer Service | "Customer Service" | Success |
| EC-S-002 | Technical Support | "Technical Support" | Success |
| EC-S-003 | Sales | "Sales" | Success |
| EC-S-004 | Billing | "Billing" | Success |
| EC-S-005 | Other | "Other" | Success |

#### Invalid Equivalence Classes:
| Class ID | Description | Test Data | Expected Result |
|----------|-------------|-----------|-----------------|
| EC-S-I001 | Empty service type | "" | Error: Service type required |
| EC-S-I002 | Invalid service type | "Invalid Service" | Error: Invalid service type |

---

## 3. 📊 Decision Table Testing

Testing different combinations of conditions and their corresponding actions.

### User Login Decision Table

| Test Case | Username Valid | Password Valid | User Exists | Expected Result |
|-----------|----------------|----------------|-------------|-----------------|
| DT-001 | ✅ | ✅ | ✅ | Login Success |
| DT-002 | ✅ | ✅ | ❌ | Login Failed - User not found |
| DT-003 | ✅ | ❌ | ✅ | Login Failed - Invalid password |
| DT-004 | ✅ | ❌ | ❌ | Login Failed - Invalid credentials |
| DT-005 | ❌ | ✅ | ✅ | Login Failed - Invalid username |
| DT-006 | ❌ | ✅ | ❌ | Login Failed - Invalid username |
| DT-007 | ❌ | ❌ | ✅ | Login Failed - Invalid credentials |
| DT-008 | ❌ | ❌ | ❌ | Login Failed - Invalid credentials |

### Feedback Submission Decision Table

| Test Case | User Logged In | Service Selected | Rating Given | Comments | Expected Result |
|-----------|----------------|------------------|--------------|----------|-----------------|
| DT-F-001 | ✅ | ✅ | ✅ | ✅ | Feedback Submitted |
| DT-F-002 | ✅ | ✅ | ✅ | ❌ | Feedback Submitted |
| DT-F-003 | ✅ | ✅ | ❌ | ✅ | Error - Rating required |
| DT-F-004 | ✅ | ❌ | ✅ | ✅ | Error - Service type required |
| DT-F-005 | ❌ | ✅ | ✅ | ✅ | Error - Authentication required |

### Admin Access Decision Table

| Test Case | User Logged In | Is Admin | Accessing Admin Panel | Expected Result |
|-----------|----------------|----------|----------------------|-----------------|
| DT-A-001 | ✅ | ✅ | ✅ | Access Granted |
| DT-A-002 | ✅ | ❌ | ✅ | Access Denied |
| DT-A-003 | ❌ | ✅ | ✅ | Redirect to Login |
| DT-A-004 | ❌ | ❌ | ✅ | Redirect to Login |

---

## 4. 🔍 Error Guessing

Testing based on intuition and experience to find errors that may not be caught by formal techniques.

### Authentication Error Guessing

| Test Case ID | Test Scenario | Test Data | Expected Behavior |
|--------------|---------------|-----------|-------------------|
| EG-001 | SQL Injection in username | "admin'; DROP TABLE users; --" | Input sanitized, no SQL execution |
| EG-002 | XSS in username | "<script>alert('xss')</script>" | Input escaped, no script execution |
| EG-003 | Very long password | "a" × 1000 | Graceful handling, appropriate error |
| EG-004 | Unicode characters | "üšér123" | Proper Unicode support |
| EG-005 | Leading/trailing spaces | " admin " | Spaces trimmed or handled |
| EG-006 | Case sensitivity | "ADMIN" vs "admin" | Consistent case handling |
| EG-007 | Rapid repeated login attempts | Multiple quick requests | Rate limiting or proper handling |
| EG-008 | Session timeout | Expired session token | Proper session management |

### Feedback Submission Error Guessing

| Test Case ID | Test Scenario | Test Data | Expected Behavior |
|--------------|---------------|-----------|-------------------|
| EG-F-001 | Extremely long comments | "a" × 10000 | Character limit enforced |
| EG-F-002 | Special characters in comments | "!@#$%^&*(){}[]" | Proper character handling |
| EG-F-003 | HTML injection in comments | "<h1>Test</h1>" | HTML escaped/sanitized |
| EG-F-004 | Emoji in comments | "Great service! 😊👍" | Unicode emoji support |
| EG-F-005 | Negative rating values | Rating = -1 | Input validation prevents negative |
| EG-F-006 | Decimal rating values | Rating = 3.5 | Proper number handling |
| EG-F-007 | Non-numeric rating | Rating = "excellent" | Type validation enforced |
| EG-F-008 | Multiple simultaneous submissions | Rapid form submissions | Duplicate prevention |

### System Error Guessing

| Test Case ID | Test Scenario | Test Data | Expected Behavior |
|--------------|---------------|-----------|-------------------|
| EG-S-001 | Database connection failure | N/A | Graceful fallback to mock DB |
| EG-S-002 | Large file upload | >10MB file | File size validation |
| EG-S-003 | Malformed API requests | Invalid JSON | Proper error responses |
| EG-S-004 | Missing required headers | No Content-Type | Appropriate error handling |
| EG-S-005 | Browser back/forward | Navigation during forms | State management |
| EG-S-006 | Network timeout | Slow/interrupted connection | Timeout handling |
| EG-S-007 | Concurrent user sessions | Same user, multiple browsers | Session handling |
| EG-S-008 | Memory exhaustion | Large data processing | Resource management |

---

## 🧪 Test Execution Strategy

### Test Environment Setup
1. **Frontend:** React application running on localhost:3000
2. **Backend:** FastAPI server running on http://127.0.0.1:8000
3. **Database:** Mock database for isolated testing
4. **Browser:** Chrome, Firefox, Edge for cross-browser testing

### Test Data Management
- **Test Users:** Pre-defined admin and regular user accounts
- **Test Feedback:** Sample feedback entries with various ratings
- **Boundary Data:** Systematically generated boundary value test data

### Test Execution Order
1. **BVA Tests:** Execute boundary value tests first
2. **Equivalence Class Tests:** Test valid and invalid input classes
3. **Decision Table Tests:** Execute combination scenarios
4. **Error Guessing Tests:** Perform exploratory testing

### Test Reporting
- **Pass/Fail Status:** Clear indication of test results
- **Defect Logging:** Detailed bug reports for failures
- **Coverage Analysis:** Ensure all techniques cover system functionality
- **Risk Assessment:** Identify high-risk areas needing additional testing

---

## 📈 Test Metrics

### Coverage Metrics
- **Boundary Value Coverage:** 100% of identified boundaries tested
- **Equivalence Class Coverage:** All valid and invalid classes tested
- **Decision Combination Coverage:** All logical combinations tested
- **Error Scenario Coverage:** High-risk error scenarios tested

### Quality Metrics
- **Defect Detection Rate:** Number of bugs found per test technique
- **Test Case Effectiveness:** Bugs found per test case
- **Coverage Efficiency:** Percentage of system functionality tested

---

## 🔄 Continuous Testing

### Regression Testing
- Re-run all test cases after code changes
- Automated test execution for critical paths
- Impact analysis for targeted testing

### Test Maintenance
- Update test cases for new features
- Review and enhance error guessing scenarios
- Maintain test data and environment

---

This comprehensive Black-Box Testing approach ensures thorough validation of the Online Feedback Collection System's functionality, usability, and reliability across all user scenarios and edge cases.
