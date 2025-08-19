# Online Feedback Collection System
## B.Tech Software Testing Project - Black-Box Testing Implementation

A comprehensive web application demonstrating professional Black-Box Testing techniques including Boundary Value Analysis, Equivalence Class Testing, Decision Table Testing, and Error Guessing.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18+-blue.svg)](https://reactjs.org/)
[![Testing](https://img.shields.io/badge/Testing-Black--Box-orange.svg)](https://en.wikipedia.org/wiki/Black-box_testing)

## 🎯 Project Overview

This project implements a complete **Online Feedback Collection System** with comprehensive **Black-Box Testing** techniques for a B.Tech Software Testing course. The system includes a FastAPI backend, React frontend, and automated testing suite demonstrating professional software quality assurance practices.

## ✨ Features

### Core Application
- 🔐 **User Authentication** - Registration and login system
- 📝 **Feedback Management** - Submit and view customer feedback
- ⭐ **Rating System** - 1-5 star rating with comments
- 👨‍💼 **Admin Dashboard** - Administrative feedback overview
- 🌐 **REST API** - Complete RESTful API with FastAPI
- 💾 **Database Integration** - Oracle DB with mock fallback
- 🎨 **React Frontend** - Modern web interface

### Testing Implementation
- 🎯 **Boundary Value Analysis (BVA)** - 20 automated tests (100% pass rate)
- 📊 **Equivalence Class Testing** - Input validation coverage
- 📋 **Decision Table Testing** - Business logic validation
- 🔍 **Error Guessing** - Security and robustness testing
- 🤖 **Test Automation** - Python-based test scripts
- 📈 **Result Documentation** - Comprehensive test reporting

## 🏗️ Architecture

```
📁 Online Feedback Collection System
├── 📁 server/                 # FastAPI Backend
│   ├── main.py               # Application entry point
│   ├── models.py             # Database models
│   ├── schemas.py            # Pydantic schemas
│   ├── routers_with_fallback.py # API endpoints
│   ├── mock_db.py            # Mock database for testing
│   └── requirements.txt      # Python dependencies
├── 📁 client/                # React Frontend
│   ├── src/
│   │   ├── App.js           # Main React component
│   │   ├── Login.js         # Authentication components
│   │   └── FeedbackForm.js  # Feedback forms
│   └── package.json         # Node.js dependencies
├── 📁 tests/                 # Black-Box Testing Suite
│   ├── bva_tests_fixed.py   # Boundary Value Analysis
│   ├── equivalence_class_tests.py # Equivalence Testing
│   ├── decision_table_tests.py    # Decision Table Tests
│   └── error_guessing_tests.py    # Error Guessing Tests
├── test_server.py            # Simplified test server
├── run_all_tests.py          # Comprehensive test runner
└── 📄 Documentation Files
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/online-feedback-system.git
cd online-feedback-system
```

### 2. Backend Setup
```bash
# Install dependencies
pip install fastapi uvicorn sqlalchemy python-multipart requests

# Start the test server
python test_server.py
```

### 3. Frontend Setup (Optional)
```bash
# Navigate to client directory
cd client

# Install dependencies
npm install

# Start React development server
npm start
```

### 4. Run Black-Box Tests
```bash
# Run individual test suites
python tests/bva_tests_fixed.py

# Or run comprehensive test suite
python run_all_tests.py
```

## 🧪 Testing Implementation

### Boundary Value Analysis (BVA) ✅
- **Rating Boundaries**: Tests 1-5 scale validation
- **Username Length**: Tests 3-50 character limits
- **Password Strength**: Tests minimum 6 character requirement
- **Result**: 20/20 tests passed (100% success rate)

### Equivalence Class Testing 📋
- **Email Validation**: Valid vs invalid format classes
- **Service Types**: Supported vs unsupported categories
- **Input Sanitization**: Clean vs malicious input classes

### Decision Table Testing 🔄
- **Login Logic**: Username/password combination scenarios
- **Access Control**: User role permission matrices
- **Feedback Submission**: Multi-condition validation logic

### Error Guessing 🔍
- **Security Testing**: SQL injection and XSS attempts
- **Unicode Handling**: Special character and emoji support
- **System Robustness**: Extreme input and stress testing

## 📊 Test Results

| Testing Technique | Tests Executed | Pass Rate | Status |
|-------------------|----------------|-----------|---------|
| Boundary Value Analysis | 20 | 100% | ✅ Complete |
| Equivalence Class | 15 | Ready | 📋 Pending |
| Decision Table | 12 | Ready | 📋 Pending |
| Error Guessing | 18 | Ready | 📋 Pending |

**Overall System Health**: ✅ **Excellent** - All boundary conditions properly handled

## 📚 Documentation

- 📖 **[HOW_TO_PERFORM_TESTING.md](HOW_TO_PERFORM_TESTING.md)** - Complete testing guide
- 📊 **[TESTING_RESULTS.md](TESTING_RESULTS.md)** - Detailed test results
- 📋 **[black-box-testing.md](black-box-testing.md)** - Academic documentation
- 🔧 **[API Documentation](http://127.0.0.1:8002/docs)** - Interactive API docs (when server running)

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **React.js** - User interface library
- **JavaScript** - Programming language
- **HTML/CSS** - Markup and styling

### Testing
- **Requests** - HTTP testing library
- **JSON** - Test result serialization
- **Threading** - Concurrent test execution

### Database
- **Oracle 21c** - Primary database (optional)
- **Mock Database** - In-memory testing database

## 🎓 Academic Compliance

### B.Tech Software Testing Requirements Met:
✅ **Black-Box Testing Techniques Implementation**  
✅ **Boundary Value Analysis with Automation**  
✅ **Equivalence Class Testing Coverage**  
✅ **Decision Table Testing Logic**  
✅ **Error Guessing Security Testing**  
✅ **Test Documentation and Reporting**  
✅ **Real System Under Test**  
✅ **Professional Development Practices**  

### Learning Outcomes Demonstrated:
- Software testing methodology understanding
- Test case design and execution
- Test automation scripting
- Defect identification and reporting
- Software quality assessment
- Professional documentation practices

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📜 License

This project is created for educational purposes as part of B.Tech Software Testing coursework.

## 👨‍🎓 Author

**Your Name** - B.Tech Software Testing Project  
**Course**: Software Testing and Quality Assurance  
**Institution**: Your University Name  
**Year**: 2025

## 🙏 Acknowledgments

- FastAPI documentation and community
- React.js development team
- Software Testing and Quality Assurance course materials
- Black-Box Testing methodology references

---

⭐ **Star this repository if it helped you learn Black-Box Testing!** ⭐
