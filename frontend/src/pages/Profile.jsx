import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';
import { Plus, Award, ShieldAlert, User, GraduationCap, Mail } from 'lucide-react';
import api from '../api/axios';
import Loading from '../components/Loading';

const Profile = () => {
  const [profile, setProfile] = useState(null);
  const [skillsList, setSkillsList] = useState([]);
  const [rolesList, setRolesList] = useState([]);
  
  const [selectedSkillId, setSelectedSkillId] = useState('');
  const [selectedSkillLevel, setSelectedSkillLevel] = useState(3);
  const [selectedRoleId, setSelectedRoleId] = useState('');
  const [selectedRoleLevel, setSelectedRoleLevel] = useState(3);
  
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState(false);

  const fetchProfileData = async () => {
    try {
      const response = await api.get('/profile');
      setProfile(response.data);
    } catch (err) {
      console.error('Error fetching profile:', err);
      toast.error('Profil bilgileri yüklenemedi.');
    }
  };

  const fetchDropdownOptions = async () => {
    try {
      const [skillsRes, rolesRes] = await Promise.all([
        api.get('/skills'),
        api.get('/roles')
      ]);
      setSkillsList(skillsRes.data);
      setRolesList(rolesRes.data);
    } catch (err) {
      console.error('Error fetching dropdown options:', err);
    }
  };

  useEffect(() => {
    const init = async () => {
      setLoading(true);
      await Promise.all([fetchProfileData(), fetchDropdownOptions()]);
      setLoading(false);
    };
    init();
  }, []);

  const handleAddSkill = async (e) => {
    e.preventDefault();
    if (!selectedSkillId) return;
    
    setActionLoading(true);
    try {
      await api.post('/profile/skills', {
        skill_id: Number(selectedSkillId),
        level: Number(selectedSkillLevel)
      });
      setSelectedSkillId('');
      setSelectedSkillLevel(3);
      await fetchProfileData();
      toast.success('Yetenek başarıyla eklendi!');
    } catch (err) {
      console.error('Error adding skill:', err);
      toast.error(err.response?.data?.detail || 'Yetenek eklenirken bir hata oluştu.');
    } finally {
      setActionLoading(false);
    }
  };

  const handleAddRole = async (e) => {
    e.preventDefault();
    if (!selectedRoleId) return;
    
    setActionLoading(true);
    try {
      await api.post('/profile/roles', {
        role_id: Number(selectedRoleId),
        level: Number(selectedRoleLevel)
      });
      setSelectedRoleId('');
      setSelectedRoleLevel(3);
      await fetchProfileData();
      toast.success('Rol başarıyla eklendi!');
    } catch (err) {
      console.error('Error adding role:', err);
      toast.error(err.response?.data?.detail || 'Rol eklenirken bir hata oluştu.');
    } finally {
      setActionLoading(false);
    }
  };

  if (loading) {
    return <Loading />;
  }

  return (
    <motion.div 
      className="profile-page"
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <div className="page-header">
        <h1>Profilim</h1>
        <p>Üniversite bilgilerinizi, yeteneklerinizi ve rollerinizi yönetin.</p>
      </div>

      <div className="profile-grid">
        {/* Personal Details */}
        <motion.div 
          className="profile-card info-card"
          whileHover={{ y: -2 }}
          transition={{ duration: 0.2 }}
        >
          <h2>Kişisel Bilgiler</h2>
          <div className="info-details">
            <div className="info-row">
              <span className="label"><User size={16} style={{ verticalAlign: 'middle', marginRight: '0.5rem', color: 'var(--primary)' }} /> Ad Soyad</span>
              <span className="value">{profile?.name}</span>
            </div>
            <div className="info-row">
              <span className="label"><GraduationCap size={16} style={{ verticalAlign: 'middle', marginRight: '0.5rem', color: 'var(--primary)' }} /> Üniversite</span>
              <span className="value">{profile?.university}</span>
            </div>
            <div className="info-row">
              <span className="label"><GraduationCap size={16} style={{ verticalAlign: 'middle', marginRight: '0.5rem', color: 'var(--primary)' }} /> Bölüm</span>
              <span className="value">{profile?.department}</span>
            </div>
            <div className="info-row">
              <span className="label"><Mail size={16} style={{ verticalAlign: 'middle', marginRight: '0.5rem', color: 'var(--primary)' }} /> E-posta</span>
              <span className="value">{profile?.email}</span>
            </div>
          </div>
        </motion.div>

        {/* Skills Section */}
        <motion.div 
          className="profile-card skills-card"
          whileHover={{ y: -2 }}
          transition={{ duration: 0.2 }}
        >
          <h2>Yeteneklerim</h2>
          <form onSubmit={handleAddSkill} className="add-skill-form">
            <select
              value={selectedSkillId}
              onChange={(e) => setSelectedSkillId(e.target.value)}
              required
              disabled={actionLoading}
            >
              <option value="">Yetenek Seçin...</option>
              {skillsList.map((skill) => (
                <option key={skill.id} value={skill.id}>
                  {skill.name}
                </option>
              ))}
            </select>
            <select
              value={selectedSkillLevel}
              onChange={(e) => setSelectedSkillLevel(e.target.value)}
              disabled={actionLoading}
            >
              <option value={1}>Seviye 1 (Başlangıç)</option>
              <option value={2}>Seviye 2</option>
              <option value={3}>Seviye 3 (Orta)</option>
              <option value={4}>Seviye 4</option>
              <option value={5}>Seviye 5 (Uzman)</option>
            </select>
            <button
              type="submit"
              className="btn btn-primary btn-sm"
              disabled={actionLoading || !selectedSkillId}
            >
              <Plus size={16} style={{ marginRight: '0.25rem' }} /> Ekle
            </button>
          </form>

          <div className="skills-list">
            {profile?.skills && profile.skills.length > 0 ? (
              profile.skills.map((s, index) => (
                <div key={index} className="skill-item">
                  <span><Award size={16} style={{ verticalAlign: 'middle', marginRight: '0.5rem', color: 'var(--primary)' }} /> {s.skill}</span>
                  <span className="skill-level">Seviye {s.level}</span>
                </div>
              ))
            ) : (
              <p className="no-data-text">Henüz yetenek eklenmemiş.</p>
            )}
          </div>
        </motion.div>

        {/* Roles Section */}
        <motion.div 
          className="profile-card roles-card"
          whileHover={{ y: -2 }}
          transition={{ duration: 0.2 }}
        >
          <h2>Rollerim</h2>
          <form onSubmit={handleAddRole} className="add-skill-form">
            <select
              value={selectedRoleId}
              onChange={(e) => setSelectedRoleId(e.target.value)}
              required
              disabled={actionLoading}
            >
              <option value="">Rol Seçin...</option>
              {rolesList.map((role) => (
                <option key={role.id} value={role.id}>
                  {role.name}
                </option>
              ))}
            </select>
            <select
              value={selectedRoleLevel}
              onChange={(e) => setSelectedRoleLevel(e.target.value)}
              disabled={actionLoading}
            >
              <option value={1}>Seviye 1 (Başlangıç)</option>
              <option value={2}>Seviye 2</option>
              <option value={3}>Seviye 3 (Orta)</option>
              <option value={4}>Seviye 4</option>
              <option value={5}>Seviye 5 (Uzman)</option>
            </select>
            <button
              type="submit"
              className="btn btn-primary btn-sm"
              disabled={actionLoading || !selectedRoleId}
            >
              <Plus size={16} style={{ marginRight: '0.25rem' }} /> Ekle
            </button>
          </form>

          <div className="roles-list">
            {profile?.roles && profile.roles.length > 0 ? (
              profile.roles.map((r, index) => (
                <div key={index} className="role-item">
                  <span><ShieldAlert size={16} style={{ verticalAlign: 'middle', marginRight: '0.5rem', color: 'var(--secondary)' }} /> {r.role}</span>
                  <span className="role-level">Seviye {r.level}</span>
                </div>
              ))
            ) : (
              <p className="no-data-text">Henüz rol eklenmemiş.</p>
            )}
          </div>
        </motion.div>
      </div>
    </motion.div>
  );
};

export default Profile;
