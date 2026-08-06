from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

# ==================================================
# USER
# ==================================================

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))
    university: Mapped[str] = mapped_column(String(200))
    department: Mapped[str] = mapped_column(String(200))

    email: Mapped[str] = mapped_column(
        String(200),
        unique=True
    )

    password_hash: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    skills = relationship(
        "UserSkill",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    roles = relationship(
        "UserRole",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    projects = relationship(
        "Project",
        back_populates="creator",
        cascade="all, delete-orphan"
    )


# ==================================================
# SKILL
# ==================================================

class Skill(Base):
    __tablename__ = "skills"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)

    users = relationship(
        "UserSkill",
        back_populates="skill",
        cascade="all, delete-orphan"
    )

    projects = relationship(
        "ProjectSkill",
        back_populates="skill",
        cascade="all, delete-orphan"
    )


# ==================================================
# USER SKILL
# ==================================================

class UserSkill(Base):
    __tablename__ = "user_skills"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id")
    )

    level: Mapped[int] = mapped_column()

    user = relationship(
        "User",
        back_populates="skills"
    )

    skill = relationship(
        "Skill",
        back_populates="users"
    )


# ==================================================
# PROJECT
# ==================================================

class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(500))
    max_members: Mapped[int] = mapped_column()

    creator_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    creator = relationship(
        "User",
        back_populates="projects"
    )

    skills = relationship(
        "ProjectSkill",
        back_populates="project",
        cascade="all, delete-orphan"
    )

    roles = relationship(
        "ProjectRole",
        back_populates="project",
        cascade="all, delete-orphan"
    )


# ==================================================
# PROJECT SKILL
# ==================================================

class ProjectSkill(Base):
    __tablename__ = "project_skills"

    id: Mapped[int] = mapped_column(primary_key=True)

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id")
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id")
    )

    required_level: Mapped[int] = mapped_column()

    project = relationship(
        "Project",
        back_populates="skills"
    )

    skill = relationship(
        "Skill",
        back_populates="projects"
    )


# ==================================================
# ROLE
# ==================================================

class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True
    )

    users = relationship(
        "UserRole",
        back_populates="role",
        cascade="all, delete-orphan"
    )

    projects = relationship(
        "ProjectRole",
        back_populates="role",
        cascade="all, delete-orphan"
    )


# ==================================================
# USER ROLE
# ==================================================

class UserRole(Base):
    __tablename__ = "user_roles"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id")
    )

    level: Mapped[int] = mapped_column()

    user = relationship(
        "User",
        back_populates="roles"
    )

    role = relationship(
        "Role",
        back_populates="users"
    )


# ==================================================
# PROJECT ROLE
# ==================================================

class ProjectRole(Base):
    __tablename__ = "project_roles"

    id: Mapped[int] = mapped_column(primary_key=True)

    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id")
    )

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id")
    )

    required_count: Mapped[int] = mapped_column()
    required_level: Mapped[int] = mapped_column()

    project = relationship(
        "Project",
        back_populates="roles"
    )

    role = relationship(
        "Role",
        back_populates="projects"
    )