import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';
import { PlusCircle, Award, ShieldAlert } from 'lucide-react';
import api from '../api/axios';
import Loading from '../components/Loading';

const ProjectDetail = () => {
  const { projectId } = useParams();
  const navigate = useNavigate();

  const [project, setProject] = useState(null);
  const [skills, setSkills] = useState([]);
  const [roles, setRoles] = useState([]);
  const [allSkills, setAllSkills] = useState([]);
  const [allRoles, setAllRoles] = useState([]);

  // Forms states
  const [selectedSkillId, setSelectedSkillId] = useState('');
  const [selectedSkillLevel, setSelectedSkillLevel] = useState(3);
  const [selectedRoleId, setSelectedRoleId] = useState('');
  const [selectedRoleLevel, setSelectedRoleLevel] = useState(3);
  const [selectedRoleCount, setSelectedRoleCount] = useState(1);

  // States
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState(false);
  const [buildLoading, setBuildLoading] = useState(false);

  const fetchProjectInfo = async () => {
    try {
      const response = await api.get('/my-projects');
      const foundProject = response.data.find(p => p.id === Number(projectId));
      if (!foundProject) {
        toast.error('Proje bulunamadı.');
        return;
      }
      setProject(foundProject);
    } catch (err) {
      console.error('Error fetching project info:', err);
      toast.error('Proje detayları yüklenemedi.');
    }
  };

  const fetchProjectRequirements = async () => {
    try {
      const [skillsRes, rolesRes] = await Promise.all([
        api.get(`/projects/${projectId}/skills`),
        api.get(`/projects/${projectId}/roles`)
      ]);
      setSkills(skillsRes.data);
      setRoles(rolesRes.data);
    } catch (err) {
      console.error('Error fetching project requirements:', err);
    }
  };

  const fetchCatalogs = async () => {
    try {
      const [skillsCatalog, rolesCatalog] = await Promise.all([
        api.get('/skills'),
        api.get('/roles')
      ]);
      setAllSkills(skillsCatalog.data);
      setAllRoles(rolesCatalog.data);
    } catch (err) {
      console.error('Error fetching catalogs:', err);
    }
  };

  useEffect(() => {
    const init = async () => {
      setLoading(true);
      await Promise.all([
        fetchProjectInfo(),
        fetchProjectRequirements(),
        fetchCatalogs()
      ]);
      setLoading(false);
    };
    init();
  }, [projectId]);

  const handleAddSkill = async (e) => {
    e.preventDefault();
    if (!selectedSkillId) return;

    setActionLoading(true);
    try {
      await api.post(`/my-projects/${projectId}/skills`, {
        skill_id: Number(selectedSkillId),
        required_level: Number(selectedSkillLevel)
      });
      setSelectedSkillId('');
      setSelectedSkillLevel(3);
      await fetchProjectRequirements();
      toast.success('Yetenek gereksinimi eklendi!');
    } catch (err) {
      console.error('Error adding skill to project:', err);
      toast.error(err.response?.data?.detail || 'Gereksinim yeteneği eklenemedi.');
    } finally {
      setActionLoading(false);
    }
  };

  const handleAddRole = async (e) => {
    e.preventDefault();
    if (!selectedRoleId) return;

    setActionLoading(true);
    try {
      await api.post(`/my-projects/${projectId}/roles`, {
        role_id: Number(selectedRoleId),
        required_level: Number(selectedRoleLevel),
        required_count: Number(selectedRoleCount)
      });
      setSelectedRoleId('');
      setSelectedRoleLevel(3);
      setSelectedRoleCount(1);
      await fetchProjectRequirements();
      toast.success('Rol gereksinimi eklendi!');
    } catch (err) {
      console.error('Error adding role to project:', err);
      toast.error(err.response?.data?.detail || 'Gereksinim rolü eklenemedi.');
    } finally {
      setActionLoading(false);
    }
  };

  const handleBuildTeam = async () => {
    setBuildLoading(true);
    try {
      await api.get(`/projects/${projectId}/build-team`);
      toast.success('AI Takım başarıyla oluşturuldu!');
      navigate(`/team-result/${projectId}`);
    } catch (err) {
      console.error('Error building team:', err);
      toast.error(err.response?.data?.detail || 'AI Takım kurma işlemi başarısız oldu.');
    } finally {
      setBuildLoading(false);
    }
  };

  if (loading) {
    return <Loading />;
  }

  return (
    <motion.div 
      className="project-detail-page"
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      <div className="page-header-row">
        <div className="page-header">
          <h1>{project?.title}</h1>
          <p>{project?.description}</p>
          <span className="project-meta-label">👥 Maksimum Üye: {project?.max_members}</span>
        </div>
      </div>

      <div className="project-detail-grid">
        <motion.div 
          className="detail-card"
          whileHover={{ y: -2 }}
          transition={{ duration: 0.2 }}
        >
          <h2>Gerekli Yetenekler</h2>
          <form onSubmit={handleAddSkill} className="add-skill-form">
            <select
              value={selectedSkillId}
              onChange={(e) => setSelectedSkillId(e.target.value)}
              required
              disabled={actionLoading}
            >
              <option value="">Yetenek Seçin...</option>
              {allSkills.map((skill) => (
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
              <PlusCircle size={14} style={{ marginRight: '0.25rem' }} /> Ekle
            </button>
          </form>

          <div className="requirements-list">
            {skills.length > 0 ? (
              skills.map((s, index) => (
                <div key={index} className="requirement-item">
                  <span className="req-name"><Award size={16} style={{ color: 'var(--primary)', marginRight: '0.5rem', verticalAlign: 'middle' }} /> {s.skill}</span>
                  <span className="req-level-badge">Seviye {s.required_level}+</span>
                </div>
              ))
            ) : (
              <p className="no-data-text">Eklenmiş yetenek gereksinimi bulunmuyor.</p>
            )}
          </div>
        </motion.div>

        <motion.div 
          className="detail-card"
          whileHover={{ y: -2 }}
          transition={{ duration: 0.2 }}
        >
          <h2>Gerekli Roller</h2>
          <form onSubmit={handleAddRole} className="add-requirement-form">
            <div className="form-row-multi">
              <select
                value={selectedRoleId}
                onChange={(e) => setSelectedRoleId(e.target.value)}
                required
                disabled={actionLoading}
              >
                <option value="">Rol Seçin...</option>
                {allRoles.map((role) => (
                  <option key={role.id} value={role.id}>
                    {role.name}
                  </option>
                ))}
              </select>
              <input
                type="number"
                min={1}
                max={10}
                placeholder="Adet"
                value={selectedRoleCount}
                onChange={(e) => setSelectedRoleCount(e.target.value)}
                required
                disabled={actionLoading}
              />
              <select
                value={selectedRoleLevel}
                onChange={(e) => setSelectedRoleLevel(e.target.value)}
                disabled={actionLoading}
              >
                <option value={1}>Seviye 1</option>
                <option value={2}>Seviye 2</option>
                <option value={3}>Seviye 3</option>
                <option value={4}>Seviye 4</option>
                <option value={5}>Seviye 5</option>
              </select>
            </div>
            <button
              type="submit"
              className="btn btn-primary btn-sm btn-full-width"
              disabled={actionLoading || !selectedRoleId}
            >
              <PlusCircle size={14} style={{ marginRight: '0.25rem' }} /> Rol Gereksinimi Ekle
            </button>
          </form>

          <div className="requirements-list">
            {roles.length > 0 ? (
              roles.map((r, index) => (
                <div key={index} className="requirement-item">
                  <span className="req-name"><ShieldAlert size={16} style={{ color: 'var(--secondary)', marginRight: '0.5rem', verticalAlign: 'middle' }} /> {r.role}</span>
                  <div className="req-meta-badges">
                    <span className="req-count-badge">{r.required_count} Kişi</span>
                    <span className="req-level-badge">Seviye {r.required_level}+</span>
                  </div>
                </div>
              ))
            ) : (
              <p className="no-data-text">Eklenmiş rol gereksinimi bulunmuyor.</p>
            )}
          </div>
        </motion.div>
      </div>

      <div className="build-action-container">
        <motion.button
          onClick={handleBuildTeam}
          className="btn btn-primary btn-lg build-team-btn"
          disabled={buildLoading}
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
        >
          {buildLoading ? 'AI Takımı Kuruluyor...' : '🤖 AI Takımı Kur'}
        </motion.button>
      </div>
    </motion.div>
  );
};

export default ProjectDetail;
