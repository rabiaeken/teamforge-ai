import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Folder, Award, ShieldAlert, Users, PlusCircle, User, Cpu, ArrowRight } from 'lucide-react';
import api from '../api/axios';
import Loading from '../components/Loading';

const Dashboard = () => {
  const [profile, setProfile] = useState(null);
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [profileRes, projectsRes] = await Promise.all([
          api.get('/profile'),
          api.get('/my-projects')
        ]);
        setProfile(profileRes.data);
        setProjects(projectsRes.data);
      } catch (err) {
        console.error('Dashboard fetching error:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) {
    return <Loading />;
  }

  const stats = [
    { label: 'Projelerim', value: projects.length, icon: <Folder size={20} />, color: 'blue' },
    { label: 'Yeteneklerim', value: profile?.skills?.length || 0, icon: <Award size={20} />, color: 'purple' },
    { label: 'Rollerim', value: profile?.roles?.length || 0, icon: <ShieldAlert size={20} />, color: 'indigo' },
    { label: 'AI Takımları', value: projects.length > 0 ? projects.length : 0, icon: <Users size={20} />, color: 'emerald' }
  ];

  const quickActions = [
    { title: 'Yeni Proje Oluştur', desc: 'Sıfırdan yeni bir proje oluşturun', path: '/create-project', icon: <PlusCircle size={20} />, color: 'purple' },
    { title: 'Profilim', desc: 'Yeteneklerinizi ve rollerinizi güncelleyin', path: '/profile', icon: <User size={20} />, color: 'blue' },
    { title: 'Projelerim', desc: 'Oluşturduğunuz projeleri yönetin', path: '/my-projects', icon: <Folder size={20} />, color: 'indigo' },
    { title: 'AI Team Builder', desc: 'Projeleriniz için ideal takımı oluşturun', path: '/my-projects', icon: <Cpu size={20} />, color: 'emerald' }
  ];

  return (
    <motion.div 
      className="dashboard-page"
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <div className="welcome-section">
        <h1>Hello, {profile?.name || 'Kullanıcı'} 👋</h1>
        <p>Welcome back to TeamForge AI. Today is a great day to build a perfect team.</p>
      </div>

      <div className="stats-grid">
        {stats.map((stat, i) => (
          <motion.div 
            key={i} 
            className={`stat-card-premium ${stat.color}`}
            whileHover={{ y: -4, borderColor: 'var(--primary)' }}
            transition={{ type: 'spring', stiffness: 300, damping: 20 }}
          >
            <div className="stat-card-icon">{stat.icon}</div>
            <div className="stat-card-info">
              <span className="stat-card-label">{stat.label}</span>
              <span className="stat-card-value">{stat.value}</span>
            </div>
          </motion.div>
        ))}
      </div>

      <div className="dashboard-layout-grid">
        <div className="dashboard-column">
          <div className="section-header-row">
            <h2 className="section-title">Son Projeler</h2>
            {projects.length > 0 && <Link to="/my-projects" className="view-all-link">Tümünü Gör</Link>}
          </div>

          <div className="recent-projects-column-list">
            {projects.length === 0 ? (
              <div className="empty-state-small">
                <Folder size={32} style={{ color: 'var(--text-muted)', marginBottom: '0.75rem' }} />
                <h4>Henüz proje oluşturmadınız</h4>
                <p>Takım kurmak için yeni bir proje oluşturarak başlayın.</p>
              </div>
            ) : (
              projects.slice(0, 3).map((project) => (
                <motion.div 
                  key={project.id} 
                  className="project-card-premium"
                  whileHover={{ y: -2 }}
                  transition={{ duration: 0.2 }}
                >
                  <div className="project-card-header">
                    <h3>{project.title}</h3>
                  </div>
                  <p className="project-desc">{project.description}</p>
                  <div className="project-card-footer">
                    <span className="project-members-count">👥 Max Üye: {project.max_members}</span>
                    <Link to={`/projects/${project.id}`} className="btn btn-primary btn-sm">Gereksinimleri Yapılandır</Link>
                  </div>
                </motion.div>
              ))
            )}
          </div>
        </div>

        <div className="dashboard-column">
          <h2 className="section-title">Hızlı İşlemler</h2>
          <div className="quick-actions-sidebar-list">
            {quickActions.map((action, i) => (
              <motion.div 
                key={i}
                whileHover={{ x: 4, borderColor: 'var(--primary)' }}
                transition={{ type: 'spring', stiffness: 300, damping: 25 }}
                style={{ borderRadius: '1rem' }}
              >
                <Link to={action.path} className="quick-action-card">
                  <div className={`action-icon-wrapper ${action.color}`}>
                    {action.icon}
                  </div>
                  <div className="action-content">
                    <h3>{action.title}</h3>
                    <p>{action.desc}</p>
                  </div>
                  <ArrowRight size={16} className="action-arrow" />
                </Link>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  );
};

export default Dashboard;
