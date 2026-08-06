import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import toast from 'react-hot-toast';
import { ArrowLeft, RefreshCw, Trophy, Users, Award, ShieldAlert, ChevronDown, ChevronUp } from 'lucide-react';
import api from '../api/axios';
import Loading from '../components/Loading';

const TeamResult = () => {
  const { projectId } = useParams();
  const navigate = useNavigate();
  
  const [team, setTeam] = useState(null);
  const [loading, setLoading] = useState(true);
  const [rejectedOpen, setRejectedOpen] = useState(false);

  useEffect(() => {
    const fetchTeamResult = async () => {
      try {
        const response = await api.get(`/projects/${projectId}/build-team`);
        setTeam(response.data);
      } catch (err) {
        console.error('Error fetching team result:', err);
        toast.error(err.response?.data?.detail || 'Takım sonuçları yüklenemedi.');
      } finally {
        setLoading(false);
      }
    };

    fetchTeamResult();
  }, [projectId]);

  if (loading) {
    return <Loading />;
  }

  if (!team) {
    return (
      <div className="team-result-page">
        <div className="empty-state-card">
          <div className="empty-icon">🤝</div>
          <h3>Takım oluşturulamadı.</h3>
          <p>Yapay zeka analizini başlatmak için proje detaylarından gereksinimleri tanımladığınızdan emin olun.</p>
          <button 
            onClick={() => navigate(`/projects/${projectId}`)} 
            className="btn btn-primary btn-sm"
          >
            Gereksinimleri Düzenle
          </button>
        </div>
      </div>
    );
  }

  const containerVariants = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1
      }
    }
  };

  const itemVariants = {
    hidden: { opacity: 0, y: 15 },
    show: { opacity: 1, y: 0, transition: { duration: 0.3 } }
  };

  return (
    <motion.div 
      className="team-result-page"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      transition={{ duration: 0.3 }}
    >
      <div className="page-header">
        <h1>Yapay Zeka Takım Önerisi</h1>
        <p><strong>{team.project_title}</strong> projesi için en uygun adaylardan oluşturulan optimal kadro.</p>
      </div>

      {/* Top Metrics Grid */}
      <div className="stats-grid">
        <motion.div className="stat-card-premium purple" whileHover={{ y: -2 }}>
          <div className="stat-card-icon"><Trophy size={20} /></div>
          <div className="stat-card-info">
            <span className="stat-card-label">Takım Kalitesi</span>
            <span className="stat-card-value">{team.team_quality_score} / 100</span>
          </div>
        </motion.div>

        <motion.div className="stat-card-premium blue" whileHover={{ y: -2 }}>
          <div className="stat-card-icon"><Users size={20} /></div>
          <div className="stat-card-info">
            <span className="stat-card-label">Kadro Büyüklüğü</span>
            <span className="stat-card-value">{team.team_size} / {team.max_members}</span>
          </div>
        </motion.div>

        <motion.div className="stat-card-premium indigo" whileHover={{ y: -2 }}>
          <div className="stat-card-icon"><Award size={20} /></div>
          <div className="stat-card-info">
            <span className="stat-card-label">Skill Coverage</span>
            <span className="stat-card-value">%{team.skill_coverage_percentage}</span>
          </div>
        </motion.div>

        <motion.div className="stat-card-premium emerald" whileHover={{ y: -2 }}>
          <div className="stat-card-icon"><ShieldAlert size={20} /></div>
          <div className="stat-card-info">
            <span className="stat-card-label">Average Match</span>
            <span className="stat-card-value">%{team.team_analysis?.average_match}</span>
          </div>
        </motion.div>
      </div>

      {/* Recommended Members grid using large premium cards */}
      <div className="team-grid-section">
        <h2>Önerilen Takım Üyeleri</h2>
        <motion.div 
          className="members-large-grid" 
          style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '2rem', marginBottom: '2.5rem' }}
          variants={containerVariants}
          initial="hidden"
          animate="show"
        >
          {team.selected_members.map((member) => (
            <motion.div 
              key={member.user_id} 
              className="member-premium-card-large"
              variants={itemVariants}
              whileHover={{ y: -4, borderColor: 'var(--primary)' }}
              style={{
                backgroundColor: 'var(--bg-secondary)',
                border: '1px solid var(--border-color)',
                borderRadius: '1rem',
                padding: '2rem',
                display: 'flex',
                flexDirection: 'column',
                gap: '1.25rem'
              }}
            >
              <div className="member-premium-header" style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <div className="member-avatar-large" style={{
                  width: '54px',
                  height: '54px',
                  borderRadius: '50%',
                  background: 'linear-gradient(135deg, var(--primary), var(--secondary))',
                  color: 'white',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontWeight: '700',
                  fontSize: '1.25rem'
                }}>
                  {member.user_name?.charAt(0)}
                </div>
                <div className="member-meta-main" style={{ flex: 1 }}>
                  <h3 style={{ fontSize: '1.15rem', fontWeight: '600' }}>{member.user_name}</h3>
                  <p style={{ color: 'var(--text-secondary)', fontSize: '0.85rem', marginTop: '0.15rem' }}>{member.recommended_role}</p>
                </div>
                <span className="match-badge">%{member.match_percentage} Match</span>
              </div>

              <div className="member-premium-body" style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                <div className="contribution-skills-container">
                  <h4 style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', marginBottom: '0.5rem', fontWeight: '600' }}>Katkı Sağlayacağı Yetenekler</h4>
                  <div className="skills-tags-container" style={{ display: 'flex', flexWrap: 'wrap', gap: '0.4rem' }}>
                    {member.contribution_skills.map((skill, index) => (
                      <span key={index} className="skill-tag covered">{skill}</span>
                    ))}
                  </div>
                </div>

                <div className="reason-container" style={{ backgroundColor: 'var(--bg-tertiary)', padding: '1rem', borderRadius: '0.5rem', fontSize: '0.85rem', border: '1px solid var(--border-color)' }}>
                  <strong style={{ color: 'var(--primary)', display: 'block', marginBottom: '0.25rem' }}>Eşleştirme Gerekçesi</strong>
                  <p style={{ color: 'var(--text-secondary)', lineHeight: '1.4' }}>{member.recommendation_reason}</p>
                </div>
              </div>
            </motion.div>
          ))}
        </motion.div>
      </div>

      {/* Analysis and Badges */}
      <div className="coverage-analysis-grid" style={{ marginBottom: '2.5rem' }}>
        {/* Radar metrics */}
        <div className="content-card">
          <h2>Detaylı Takım Analizi</h2>
          <div className="analysis-list">
            <div className="analysis-item">
              <span className="label">Ortalama Uyum Oranı:</span>
              <span className="value">%{team.team_analysis?.average_match}</span>
            </div>
            <div className="analysis-item">
              <span className="label">Yetenek Kapsama Oranı:</span>
              <span className="value">%{team.team_analysis?.skill_coverage}</span>
            </div>
            <div className="analysis-item">
              <span className="label">Rol Kapsama Oranı:</span>
              <span className="value">%{team.team_analysis?.role_coverage}</span>
            </div>
            <div className="analysis-item">
              <span className="label">Yetenek Çeşitliliği (Diversity):</span>
              <span className="value">%{team.team_analysis?.skill_diversity}</span>
            </div>
          </div>
        </div>

        {/* Skill distributions */}
        <div className="content-card">
          <h2>Yetenek Dağılımı</h2>
          <div className="badge-section">
            <h4 style={{ marginBottom: '0.75rem', fontSize: '0.9rem', color: 'var(--text-secondary)' }}>Karşılanan Yetenekler</h4>
            <div className="skills-tags-container" style={{ marginBottom: '1.5rem' }}>
              {team.covered_skills.length > 0 ? (
                team.covered_skills.map((skill, index) => (
                  <span key={index} className="skill-tag covered">{skill}</span>
                ))
              ) : (
                <span className="no-data-text">Karşılanan yetenek bulunmuyor.</span>
              )}
            </div>

            <h4 style={{ marginBottom: '0.75rem', fontSize: '0.9rem', color: 'var(--text-secondary)' }}>Eksik Yetenekler</h4>
            <div className="skills-tags-container">
              {team.missing_skills.length > 0 ? (
                team.missing_skills.map((skill, index) => (
                  <span key={index} className="skill-tag missing">{skill}</span>
                ))
              ) : (
                <span className="skill-tag covered">Eksik yetenek kalmadı! 🎉</span>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Accordion Rejected Candidates */}
      {team.rejected_candidates && team.rejected_candidates.length > 0 && (
        <div className="collapsible-section" style={{ marginBottom: '3rem' }}>
          <div 
            className="collapsible-header" 
            onClick={() => setRejectedOpen(!rejectedOpen)}
          >
            <h3>Seçilmeyen Adaylar ({team.rejected_candidates.length})</h3>
            <span className="chevron">
              {rejectedOpen ? <ChevronUp size={16} /> : <ChevronDown size={16} />}
            </span>
          </div>
          {rejectedOpen && (
            <div className="collapsible-content">
              {team.rejected_candidates.map((cand, i) => (
                <div key={i} className="rejected-item">
                  <div className="rejected-name">👤 {cand.user_name}</div>
                  <p className="rejected-reason">{cand.reason}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Navigation actions */}
      <div className="build-action-container footer-actions">
        <Link to="/my-projects" className="btn btn-secondary btn-lg">
          <ArrowLeft size={16} style={{ marginRight: '0.5rem', verticalAlign: 'middle' }} /> Back to Projects
        </Link>
        <Link to={`/projects/${projectId}`} className="btn btn-primary btn-lg build-team-btn">
          <RefreshCw size={16} style={{ marginRight: '0.5rem', verticalAlign: 'middle' }} /> Create Another Team
        </Link>
      </div>
    </motion.div>
  );
};

export default TeamResult;
