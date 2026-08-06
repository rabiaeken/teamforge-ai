import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';
import api from '../api/axios';

const CreateProject = () => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [maxMembers, setMaxMembers] = useState(4);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!title.trim() || !description.trim()) {
      toast.error('Lütfen tüm alanları doldurun.');
      return;
    }
    
    if (Number(maxMembers) < 1) {
      toast.error('Maksimum üye sayısı en az 1 olmalıdır.');
      return;
    }

    setLoading(true);

    try {
      await api.post('/my-projects', {
        title: title.trim(),
        description: description.trim(),
        max_members: Number(maxMembers)
      });
      toast.success('Proje başarıyla oluşturuldu!');
      navigate('/my-projects');
    } catch (err) {
      console.error('Error creating project:', err);
      toast.error(err.response?.data?.detail || 'Proje oluşturulurken bir hata oluştu.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <motion.div 
      className="create-project-page"
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <div className="page-header">
        <h1>Yeni Proje Oluştur</h1>
        <p>Projenizin başlığını, açıklamasını ve takım sınırlarını belirleyerek ilk adımı atın.</p>
      </div>

      <div className="form-card">
        <form onSubmit={handleSubmit} className="project-form">
          <div className="form-group">
            <label>Proje Adı</label>
            <input 
              type="text" 
              placeholder="Örn: Otonom Drone Rota Planlama" 
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              disabled={loading}
              required
            />
          </div>
          <div className="form-group">
            <label>Açıklama</label>
            <textarea 
              rows={5}
              placeholder="Projenin hedefleri, kullanılacak teknolojiler ve hedeflenen çıktılar hakkında detaylı bilgi verin..." 
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              disabled={loading}
              required
            />
          </div>
          <div className="form-group">
            <label>Maksimum Takım Üyesi Sayısı</label>
            <input 
              type="number" 
              min={1}
              max={20}
              value={maxMembers}
              onChange={(e) => setMaxMembers(e.target.value)}
              disabled={loading}
              required
            />
          </div>
          <button 
            type="submit" 
            className="btn btn-primary"
            disabled={loading}
          >
            {loading ? 'Oluşturuluyor...' : 'Projeyi Oluştur'}
          </button>
        </form>
      </div>
    </motion.div>
  );
};

export default CreateProject;
