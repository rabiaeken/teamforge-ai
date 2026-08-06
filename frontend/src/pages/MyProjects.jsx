import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';
import { Folder, PlusCircle, Users } from 'lucide-react';
import api from '../api/axios';
import Loading from '../components/Loading';

const MyProjects = () => {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchProjects = async () => {
      try {
        const response = await api.get('/my-projects');
        setProjects(response.data);
      } catch (err) {
        console.error('Error fetching my projects:', err);
        toast.error('Projeler yüklenemedi. Lütfen oturum açın.');
      } finally {
        setLoading(false);
      }
    };

    fetchProjects();
  }, []);

  if (loading) {
    return <Loading />;
  }

  return (
    <motion.div 
      className="my-projects-page"
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <div className="page-header-row">
        <div className="page-header">
          <h1>Projelerim</h1>
          <p>Sahibi olduğunuz projeleri yönetin ve takımları analiz edin.</p>
        </div>
        <button 
          onClick={() => navigate('/create-project')} 
          className="btn btn-primary"
        >
          <PlusCircle size={16} style={{ marginRight: '0.5rem' }} /> Yeni Proje Oluştur
        </button>
      </div>

      {projects.length === 0 ? (
        <div className="empty-state-card">
          <Folder size={48} className="empty-icon" />
          <h3>Henüz proje oluşturmadınız.</h3>
          <p>Yapay zeka ile takımınızı kurmak için ilk projenizi hemen oluşturun.</p>
          <button 
            onClick={() => navigate('/create-project')} 
            className="btn btn-primary btn-sm"
          >
            İlk Projemi Oluştur
          </button>
        </div>
      ) : (
        <div className="projects-grid">
          {projects.map((project, i) => (
            <motion.div 
              key={project.id} 
              className="project-card-premium"
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: i * 0.05 }}
              whileHover={{ y: -4, borderColor: 'var(--primary)' }}
            >
              <div className="project-card-header">
                <h3>{project.title}</h3>
              </div>
              <p className="project-desc">{project.description}</p>
              <div className="project-card-footer">
                <span className="project-members-count"><Users size={14} style={{ marginRight: '0.25rem', verticalAlign: 'middle' }} /> {project.max_members} Max Üye</span>
                <Link 
                  to={`/projects/${project.id}`} 
                  className="btn btn-primary btn-sm"
                >
                  Proje Detayına Git
                </Link>
              </div>
            </motion.div>
          ))}
        </div>
      )}
    </motion.div>
  );
};

export default MyProjects;
