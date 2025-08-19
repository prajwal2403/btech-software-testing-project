import React, { useState, useEffect } from 'react';
import { feedbackAPI, systemAPI, Feedback } from '../services/api';

interface AdminDashboardProps {
  user: any;
}

const AdminDashboard: React.FC<AdminDashboardProps> = ({ user }) => {
  const [feedbacks, setFeedbacks] = useState<Feedback[]>([]);
  const [systemStatus, setSystemStatus] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [feedbackData, statusData] = await Promise.all([
        feedbackAPI.getAll(),
        systemAPI.getStatus()
      ]);
      setFeedbacks(feedbackData);
      setSystemStatus(statusData);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to fetch data');
    } finally {
      setLoading(false);
    }
  };

  const getServiceTypeStats = () => {
    const stats: { [key: string]: { count: number; avgRating: number } } = {};
    
    feedbacks.forEach(feedback => {
      if (!stats[feedback.service_type]) {
        stats[feedback.service_type] = { count: 0, avgRating: 0 };
      }
      stats[feedback.service_type].count++;
    });

    // Calculate average ratings
    Object.keys(stats).forEach(serviceType => {
      const serviceRatings = feedbacks
        .filter(f => f.service_type === serviceType)
        .map(f => f.rating);
      stats[serviceType].avgRating = 
        serviceRatings.reduce((sum, rating) => sum + rating, 0) / serviceRatings.length;
    });

    return stats;
  };

  const getRatingDistribution = () => {
    const distribution = { 1: 0, 2: 0, 3: 0, 4: 0, 5: 0 };
    feedbacks.forEach(feedback => {
      distribution[feedback.rating as keyof typeof distribution]++;
    });
    return distribution;
  };

  if (loading) {
    return <div style={{ textAlign: 'center', padding: '20px' }}>Loading dashboard...</div>;
  }

  if (error) {
    return <div style={{ textAlign: 'center', padding: '20px', color: 'red' }}>Error: {error}</div>;
  }

  const serviceStats = getServiceTypeStats();
  const ratingDistribution = getRatingDistribution();
  const totalFeedback = feedbacks.length;
  const avgRating = totalFeedback > 0 
    ? (feedbacks.reduce((sum, f) => sum + f.rating, 0) / totalFeedback).toFixed(2)
    : '0';

  return (
    <div style={{ maxWidth: '1200px', margin: '20px auto', padding: '20px' }}>
      <h2>Admin Dashboard</h2>
      
      {/* System Status */}
      <div style={{ marginBottom: '30px', padding: '15px', backgroundColor: '#f8f9fa', borderRadius: '8px' }}>
        <h3>System Status</h3>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '15px' }}>
          <div>
            <strong>Database:</strong> 
            <span style={{ 
              marginLeft: '10px', 
              color: systemStatus?.status === 'oracle' ? 'green' : 'orange',
              fontWeight: 'bold'
            }}>
              {systemStatus?.status === 'oracle' ? 'Oracle Connected' : 'Mock Database'}
            </span>
          </div>
          <div><strong>Total Users:</strong> 2+ (system users)</div>
          <div><strong>Total Feedback:</strong> {totalFeedback}</div>
          <div><strong>Average Rating:</strong> {avgRating}/5</div>
        </div>
      </div>

      {/* Overview Stats */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '20px', marginBottom: '30px' }}>
        {/* Rating Distribution */}
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
          <h4>Rating Distribution</h4>
          {Object.entries(ratingDistribution).map(([rating, count]) => (
            <div key={rating} style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '5px' }}>
              <span>{'★'.repeat(parseInt(rating))}☆</span>
              <span>{count} ({totalFeedback > 0 ? ((count / totalFeedback) * 100).toFixed(1) : 0}%)</span>
            </div>
          ))}
        </div>

        {/* Service Type Stats */}
        <div style={{ padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
          <h4>Service Performance</h4>
          {Object.entries(serviceStats).map(([serviceType, stats]) => (
            <div key={serviceType} style={{ marginBottom: '10px', fontSize: '14px' }}>
              <div style={{ fontWeight: 'bold' }}>{serviceType}</div>
              <div style={{ marginLeft: '10px', color: '#666' }}>
                {stats.count} feedback(s) • Avg: {stats.avgRating.toFixed(1)}★
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Recent Feedback */}
      <div style={{ marginBottom: '30px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
          <h3>Recent Feedback</h3>
          <button 
            onClick={fetchData}
            style={{ 
              padding: '8px 16px', 
              backgroundColor: '#17a2b8', 
              color: 'white', 
              border: 'none', 
              borderRadius: '4px',
              cursor: 'pointer'
            }}
          >
            Refresh Data
          </button>
        </div>

        <div style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', border: '1px solid #ddd' }}>
            <thead>
              <tr style={{ backgroundColor: '#f8f9fa' }}>
                <th style={{ padding: '12px', border: '1px solid #ddd', textAlign: 'left' }}>ID</th>
                <th style={{ padding: '12px', border: '1px solid #ddd', textAlign: 'left' }}>Service</th>
                <th style={{ padding: '12px', border: '1px solid #ddd', textAlign: 'left' }}>Rating</th>
                <th style={{ padding: '12px', border: '1px solid #ddd', textAlign: 'left' }}>Comments</th>
                <th style={{ padding: '12px', border: '1px solid #ddd', textAlign: 'left' }}>Date</th>
              </tr>
            </thead>
            <tbody>
              {feedbacks.slice(0, 10).map((feedback) => (
                <tr key={feedback.id}>
                  <td style={{ padding: '12px', border: '1px solid #ddd' }}>#{feedback.id}</td>
                  <td style={{ padding: '12px', border: '1px solid #ddd' }}>{feedback.service_type}</td>
                  <td style={{ padding: '12px', border: '1px solid #ddd' }}>
                    {'★'.repeat(feedback.rating)}☆ ({feedback.rating}/5)
                  </td>
                  <td style={{ padding: '12px', border: '1px solid #ddd', maxWidth: '300px' }}>
                    {feedback.comments ? 
                      (feedback.comments.length > 100 ? 
                        feedback.comments.substring(0, 100) + '...' : 
                        feedback.comments
                      ) : 
                      'No comments'
                    }
                  </td>
                  <td style={{ padding: '12px', border: '1px solid #ddd', fontSize: '12px' }}>
                    {new Date(feedback.created_at).toLocaleDateString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {feedbacks.length > 10 && (
          <div style={{ textAlign: 'center', marginTop: '15px', color: '#666' }}>
            Showing 10 of {feedbacks.length} total feedback entries
          </div>
        )}
      </div>

      {/* Action Panel */}
      <div style={{ padding: '20px', backgroundColor: '#fff3cd', borderRadius: '8px', border: '1px solid #ffeaa7' }}>
        <h4>Admin Actions</h4>
        <div style={{ display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
          <button 
            onClick={() => alert('Export functionality would be implemented here')}
            style={{ 
              padding: '8px 16px', 
              backgroundColor: '#28a745', 
              color: 'white', 
              border: 'none', 
              borderRadius: '4px',
              cursor: 'pointer'
            }}
          >
            Export Data
          </button>
          <button 
            onClick={() => alert('Report generation would be implemented here')}
            style={{ 
              padding: '8px 16px', 
              backgroundColor: '#dc3545', 
              color: 'white', 
              border: 'none', 
              borderRadius: '4px',
              cursor: 'pointer'
            }}
          >
            Generate Report
          </button>
          <button 
            onClick={() => window.open('http://127.0.0.1:8000/docs', '_blank')}
            style={{ 
              padding: '8px 16px', 
              backgroundColor: '#6f42c1', 
              color: 'white', 
              border: 'none', 
              borderRadius: '4px',
              cursor: 'pointer'
            }}
          >
            API Documentation
          </button>
        </div>
      </div>
    </div>
  );
};

export default AdminDashboard;
