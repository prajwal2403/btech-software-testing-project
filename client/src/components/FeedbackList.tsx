import React, { useState, useEffect } from 'react';
import { feedbackAPI, Feedback } from '../services/api';

interface FeedbackListProps {
  user: any;
  refreshTrigger: number;
}

const FeedbackList: React.FC<FeedbackListProps> = ({ user, refreshTrigger }) => {
  const [feedbacks, setFeedbacks] = useState<Feedback[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchFeedbacks = async () => {
    try {
      setLoading(true);
      const data = await feedbackAPI.getAll();
      setFeedbacks(data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to fetch feedback');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchFeedbacks();
  }, [refreshTrigger]);

  const renderStars = (rating: number) => {
    return '★'.repeat(rating) + '☆'.repeat(5 - rating);
  };

  const formatDate = (dateString: string) => {
    try {
      return new Date(dateString).toLocaleString();
    } catch {
      return dateString;
    }
  };

  if (loading) {
    return <div style={{ textAlign: 'center', padding: '20px' }}>Loading feedback...</div>;
  }

  if (error) {
    return <div style={{ textAlign: 'center', padding: '20px', color: 'red' }}>Error: {error}</div>;
  }

  return (
    <div style={{ maxWidth: '800px', margin: '20px auto', padding: '20px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h3>Feedback History</h3>
        <button 
          onClick={fetchFeedbacks}
          style={{ 
            padding: '8px 16px', 
            backgroundColor: '#17a2b8', 
            color: 'white', 
            border: 'none', 
            borderRadius: '4px',
            cursor: 'pointer'
          }}
        >
          Refresh
        </button>
      </div>

      {feedbacks.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '40px', color: '#666' }}>
          No feedback found. Be the first to submit feedback!
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
          {feedbacks.map((feedback) => (
            <div 
              key={feedback.id} 
              style={{ 
                border: '1px solid #ddd', 
                borderRadius: '8px', 
                padding: '15px',
                backgroundColor: feedback.user_id === user.user_id ? '#f8f9fa' : 'white'
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '10px' }}>
                <div>
                  <strong style={{ color: '#007bff' }}>{feedback.service_type}</strong>
                  {feedback.user_id === user.user_id && (
                    <span style={{ marginLeft: '10px', fontSize: '12px', color: '#28a745', fontWeight: 'bold' }}>
                      (Your feedback)
                    </span>
                  )}
                </div>
                <div style={{ fontSize: '18px', color: '#ffc107' }}>
                  {renderStars(feedback.rating)}
                  <span style={{ marginLeft: '5px', color: '#666', fontSize: '14px' }}>
                    ({feedback.rating}/5)
                  </span>
                </div>
              </div>
              
              {feedback.comments && (
                <div style={{ marginBottom: '10px', color: '#333', lineHeight: '1.5' }}>
                  {feedback.comments}
                </div>
              )}
              
              <div style={{ fontSize: '12px', color: '#666', display: 'flex', justifyContent: 'space-between' }}>
                <span>Feedback ID: #{feedback.id}</span>
                <span>Submitted: {formatDate(feedback.created_at)}</span>
              </div>
            </div>
          ))}
        </div>
      )}

      <div style={{ marginTop: '20px', padding: '15px', backgroundColor: '#e9ecef', borderRadius: '4px' }}>
        <strong>Statistics:</strong>
        <div style={{ marginTop: '10px', display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: '10px' }}>
          <div>Total Feedback: {feedbacks.length}</div>
          <div>Your Feedback: {feedbacks.filter(f => f.user_id === user.user_id).length}</div>
          <div>
            Average Rating: {
              feedbacks.length > 0 
                ? (feedbacks.reduce((sum, f) => sum + f.rating, 0) / feedbacks.length).toFixed(1)
                : 'N/A'
            }
          </div>
        </div>
      </div>
    </div>
  );
};

export default FeedbackList;
