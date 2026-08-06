import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { User, LogOut, ChevronDown, ChevronUp } from 'lucide-react';
import api from '../api/axios';

const Navbar = () => {
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const [userProfile, setUserProfile] = useState(null);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const res = await api.get('/profile');
        setUserProfile(res.data);
      } catch (err) {
        console.error('Navbar profile fetch error:', err);
      }
    };
    fetchProfile();
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    navigate('/login');
  };

  return (
    <nav className="navbar">
      <div className="navbar-logo">
        <Link to="/">TeamForge <span className="highlight">AI</span></Link>
      </div>
      <div className="navbar-user-menu">
        <div className="user-profile-trigger" onClick={() => setDropdownOpen(!dropdownOpen)}>
          <div className="avatar-placeholder">
            {userProfile?.name?.charAt(0) || 'U'}
          </div>
          <span className="user-name-display">{userProfile?.name || 'Kullanıcı'}</span>
          <span className="chevron-icon">
            {dropdownOpen ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
          </span>
        </div>
        
        {dropdownOpen && (
          <div className="dropdown-menu">
            <Link to="/profile" className="dropdown-item" onClick={() => setDropdownOpen(false)}>
              <User size={14} /> Profilim
            </Link>
            <button onClick={handleLogout} className="dropdown-item logout-item">
              <LogOut size={14} /> Çıkış Yap
            </button>
          </div>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
