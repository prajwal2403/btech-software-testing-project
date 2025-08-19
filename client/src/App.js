import React, { useState } from 'react';
import './App.css';
import Login from './components/Login';
import Register from './components/Register';
import FeedbackForm from './components/FeedbackForm';
import FeedbackList from './components/FeedbackList';
import AdminDashboard from './components/AdminDashboard';

function App() {
  const [currentView, setCurrentView] = useState('login');
  const [user, setUser] = useState(null);
  const [feedbackRefreshTrigger, setFeedbackRefreshTrigger] = useState(0);

  const handleLogin = (userData) => {
    setUser(userData);
    setCurrentView('dashboard');
  };

  const handleLogout = () => {
    setUser(null);
    setCurrentView('login');
  };

  const handleFeedbackSubmitted = () => {
    setFeedbackRefreshTrigger(prev => prev + 1);
  };

  const renderHeader = () => (
    <header style={{ 
      backgroundColor: '#007bff', 
      color: 'white', 
      padding: '15px 20px',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center'
    }}>
      <h1 style={{ margin: 0 }}>Online Feedback Collection System</h1>
      {user && (
        <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
          <span>Welcome, {user.username || user.email}!</span>
          {user.is_admin && (
            <span style={{ 
              backgroundColor: '#28a745', 
              padding: '4px 8px', 
              borderRadius: '4px', 
              fontSize: '12px' 
            }}>
              ADMIN
            </span>
          )}
          <button 
            onClick={handleLogout}
            style={{ 
              padding: '8px 16px', 
              backgroundColor: '#dc3545', 
              color: 'white', 
              border: 'none', 
              borderRadius: '4px',
              cursor: 'pointer'
            }}
          >
            Logout
          </button>
        </div>
      )}
    </header>
  );

  const renderContent = () => {
    if (!user) {
      switch (currentView) {
        case 'register':
          return <Register onSwitchToLogin={() => setCurrentView('login')} />;
        default:
          return (
            <Login 
              onLogin={handleLogin} 
              onSwitchToRegister={() => setCurrentView('register')} 
            />
          );
      }
    }

    // User is logged in
    if (user.is_admin) {
      return <AdminDashboard user={user} />;
    } else {
      return (
        <div>
          <FeedbackForm user={user} onFeedbackSubmitted={handleFeedbackSubmitted} />
          <FeedbackList user={user} refreshTrigger={feedbackRefreshTrigger} />
        </div>
      );
    }
  };

  return (
    <div className="App">
      {renderHeader()}
      <main style={{ minHeight: 'calc(100vh - 80px)', backgroundColor: '#f8f9fa' }}>
        {renderContent()}
      </main>
      
      {/* Footer */}
      <footer style={{ 
        backgroundColor: '#343a40', 
        color: 'white', 
        textAlign: 'center', 
        padding: '15px',
        marginTop: 'auto'
      }}>
        <p style={{ margin: 0 }}>
          Online Feedback Collection System | B.Tech Software Testing Project | 
          <a 
            href="http://127.0.0.1:8000/docs" 
            target="_blank" 
            rel="noopener noreferrer"
            style={{ color: '#17a2b8', marginLeft: '10px' }}
          >
            API Documentation
          </a>
        </p>
      </footer>
    </div>
  );
}

export default App;
