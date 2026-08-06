import React, { useEffect, useState } from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Folder, PlusCircle, User } from 'lucide-react';
import api from '../api/axios';

const Sidebar = () => {
  const [userProfile, setUserProfile] = useState(null);

  useEffect(() => {
    const fetchProfile = async () => {
      try {
        const res = await api.get('/profile');
        setUserProfile(res.data);
      } catch (err) {
        console.error('Sidebar profile error:', err);
      }
    };
    fetchProfile();
  }, []);

  return (
    <aside className="sidebar">
      <div className="sidebar-menu">
        <NavLink to="/" className={({ isActive }) => isActive ? 'menu-item active' : 'menu-item'} end>
          <LayoutDashboard size={18} /> Dashboard
        </NavLink>
        <NavLink to="/my-projects" className={({ isActive }) => isActive ? 'menu-item active' : 'menu-item'}>
          <Folder size={18} /> Projelerim
        </NavLink>
        <NavLink to="/create-project" className={({ isActive }) => isActive ? 'menu-item active' : 'menu-item'}>
          <PlusCircle size={18} /> Proje Oluştur
        </NavLink>
        <NavLink to="/profile" className={({ isActive }) => isActive ? 'menu-item active' : 'menu-item'}>
          <User size={18} /> Profilim
        </NavLink>
      </div>

      <div className="sidebar-footer">
        <div className="user-avatar-mini">
          {userProfile?.name?.charAt(0) || 'U'}
        </div>
        <div className="user-info-mini">
          <div className="name">{userProfile?.name || 'Yükleniyor...'}</div>
          <div className="email">{userProfile?.email || ''}</div>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
