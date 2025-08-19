import React, { useState } from 'react';
import { feedbackAPI, FeedbackData } from '../services/api';

interface FeedbackFormProps {
  user: any;
  onFeedbackSubmitted: () => void;
}

const FeedbackForm: React.FC<FeedbackFormProps> = ({ user, onFeedbackSubmitted }) => {
  const [formData, setFormData] = useState<Omit<FeedbackData, 'user_id'>>({
    service_type: '',
    rating: 5,
    comments: ''
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const serviceTypes = [
    'Customer Service',
    'Technical Support',
    'Sales',
    'Billing',
    'Product Quality',
    'Website/App Experience',
    'Delivery Service',
    'Other'
  ];

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const feedbackData: FeedbackData = {
        ...formData,
        user_id: user.user_id
      };
      
      await feedbackAPI.submit(feedbackData);
      setSuccess('Feedback submitted successfully!');
      setFormData({ service_type: '', rating: 5, comments: '' });
      onFeedbackSubmitted();
      
      setTimeout(() => setSuccess(''), 3000);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to submit feedback');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target;
    setFormData({
      ...formData,
      [name]: name === 'rating' ? parseInt(value) : value
    });
  };

  return (
    <div style={{ maxWidth: '600px', margin: '20px auto', padding: '20px', border: '1px solid #ddd', borderRadius: '8px' }}>
      <h3>Submit Feedback</h3>
      <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '15px' }}>
        <div>
          <label>Service Type:</label>
          <select
            name="service_type"
            value={formData.service_type}
            onChange={handleChange}
            required
            style={{ width: '100%', padding: '8px', marginTop: '5px' }}
          >
            <option value="">Select a service...</option>
            {serviceTypes.map(type => (
              <option key={type} value={type}>{type}</option>
            ))}
          </select>
        </div>

        <div>
          <label>Rating (1-5):</label>
          <div style={{ display: 'flex', gap: '10px', marginTop: '5px', alignItems: 'center' }}>
            {[1, 2, 3, 4, 5].map(rating => (
              <label key={rating} style={{ display: 'flex', alignItems: 'center', gap: '5px' }}>
                <input
                  type="radio"
                  name="rating"
                  value={rating}
                  checked={formData.rating === rating}
                  onChange={handleChange}
                />
                <span style={{ fontSize: '18px' }}>
                  {'★'.repeat(rating)}{'☆'.repeat(5 - rating)}
                </span>
                <span>{rating}</span>
              </label>
            ))}
          </div>
        </div>

        <div>
          <label>Comments:</label>
          <textarea
            name="comments"
            value={formData.comments}
            onChange={handleChange}
            rows={4}
            placeholder="Please provide your detailed feedback..."
            style={{ width: '100%', padding: '8px', marginTop: '5px', resize: 'vertical' }}
          />
        </div>

        {error && <div style={{ color: 'red', fontSize: '14px' }}>{error}</div>}
        {success && <div style={{ color: 'green', fontSize: '14px' }}>{success}</div>}

        <button 
          type="submit" 
          disabled={loading}
          style={{ 
            padding: '12px', 
            backgroundColor: '#007bff', 
            color: 'white', 
            border: 'none', 
            borderRadius: '4px',
            cursor: loading ? 'not-allowed' : 'pointer',
            fontSize: '16px'
          }}
        >
          {loading ? 'Submitting...' : 'Submit Feedback'}
        </button>
      </form>
    </div>
  );
};

export default FeedbackForm;
