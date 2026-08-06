import React from 'react';

const MemberCard = ({ name, role, matchPercentage, skills }) => {
  return (
    <div className="member-card">
      <div className="member-card-header">
        <h3>{name || 'John Doe'}</h3>
        {matchPercentage !== undefined && (
          <span className="match-badge">%{matchPercentage} Match</span>
        )}
      </div>
      <p className="member-role">{role || 'Developer'}</p>
      {skills && skills.length > 0 && (
        <div className="member-skills">
          {skills.map((skill, index) => (
            <span key={index} className="skill-tag">
              {skill}
            </span>
          ))}
        </div>
      )}
    </div>
  );
};

export default MemberCard;
