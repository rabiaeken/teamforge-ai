from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models

from models import (
    Project,
    ProjectRole,
    ProjectSkill,
    Role,
    Skill,
    User,
    UserRole,
    UserSkill,
)
from schemas import (
    ProjectCreate,
    ProjectRoleCreate,
    ProjectSkillCreate,
    RoleCreate,
    SkillCreate,
    UserCreate,
    UserRoleCreate,
    UserSkillCreate,
)
from security import (
    create_access_token,
    hash_password,
    verify_password,
)


# ==================================================
# USER
# ==================================================
def create_user(db: Session, user: UserCreate):
    existing_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="A user with this email already exists."
        )

    if len(user.password) < 6:
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least 6 characters."
        )

    new_user = User(
        name=user.name,
        university=user.university,
        department=user.department,
        email=user.email,
        password_hash=hash_password(user.password),
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="A user with this email already exists."
        )

    return new_user

def get_users(db: Session):
    return db.query(User).all()


# ==================================================
# USER PROFILE
# ==================================================

def get_user_profile(
    db: Session,
    user_id: int
):
    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )

    skills_list = []
    for user_skill in user.skills:
        skills_list.append(
            {
                "skill": user_skill.skill.name,
                "level": user_skill.level
            }
        )

    roles_list = []
    for user_role in user.roles:
        roles_list.append(
            {
                "role": user_role.role.name,
                "level": user_role.level
            }
        )

    return {
        "id": user.id,
        "name": user.name,
        "university": user.university,
        "department": user.department,
        "email": user.email,
        "skills": skills_list,
        "roles": roles_list
    }


def add_skill_to_current_user(
    db: Session,
    user_id: int,
    data: UserSkillCreate
):
    data.user_id = user_id
    return add_skill_to_user(db, data)


def add_role_to_current_user(
    db: Session,
    user_id: int,
    data: UserRoleCreate
):
    data.user_id = user_id
    return add_role_to_user(db, data)


# ==================================================
# SKILL
# ==================================================

def create_skill(db: Session, skill: SkillCreate):
    existing_skill = (
        db.query(Skill)
        .filter(Skill.name == skill.name)
        .first()
    )

    if existing_skill:
        raise HTTPException(
            status_code=409,
            detail="This skill already exists."
        )

    new_skill = Skill(
        name=skill.name
    )

    try:
        db.add(new_skill)
        db.commit()
        db.refresh(new_skill)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This skill already exists."
        )

    return new_skill


def get_skills(db: Session):
    return db.query(Skill).all()

def get_roles(db: Session):
    return db.query(Role).all()


# ==================================================
# USER SKILL
# ==================================================

def add_skill_to_user(
    db: Session,
    data: UserSkillCreate
):
    if data.level < 1 or data.level > 5:
        raise HTTPException(
            status_code=400,
            detail="Skill level must be between 1 and 5."
        )

    user = (
        db.query(User)
        .filter(User.id == data.user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )

    skill = (
        db.query(Skill)
        .filter(Skill.id == data.skill_id)
        .first()
    )

    if skill is None:
        raise HTTPException(
            status_code=404,
            detail="Skill not found."
        )

    existing_user_skill = (
        db.query(UserSkill)
        .filter(
            UserSkill.user_id == data.user_id,
            UserSkill.skill_id == data.skill_id
        )
        .first()
    )

    if existing_user_skill:
        raise HTTPException(
            status_code=409,
            detail="This skill is already assigned to this user."
        )

    new_user_skill = UserSkill(
        user_id=data.user_id,
        skill_id=data.skill_id,
        level=data.level
    )

    try:
        db.add(new_user_skill)
        db.commit()
        db.refresh(new_user_skill)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This skill is already assigned to this user."
        )

    return new_user_skill


def get_user_skills(
    db: Session,
    user_id: int
):
    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )

    user_skills = (
        db.query(UserSkill)
        .filter(UserSkill.user_id == user_id)
        .all()
    )

    result = []

    for item in user_skills:
        result.append(
            {
                "skill": item.skill.name,
                "level": item.level
            }
        )

    return result


# ==================================================
# PROJECT
# ==================================================

def create_project(
    db: Session,
    project: ProjectCreate,
    creator_id: int = 1
):
    if project.max_members < 1:
        raise HTTPException(
            status_code=400,
            detail="Maximum members must be at least 1."
        )

    new_project = Project(
        title=project.title,
        description=project.description,
        max_members=project.max_members,
        creator_id=creator_id
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


def get_projects(db: Session):
    return db.query(Project).all()


def create_user_project(
    db: Session,
    project_data: ProjectCreate,
    user_id: int
):
    return create_project(db, project_data, creator_id=user_id)


def get_my_projects(
    db: Session,
    user_id: int
):
    return (
        db.query(Project)
        .filter(Project.creator_id == user_id)
        .all()
    )


# ==================================================
# PROJECT SKILL
# ==================================================

def add_skill_to_project(
    db: Session,
    data: ProjectSkillCreate
):
    if data.required_level < 1 or data.required_level > 5:
        raise HTTPException(
            status_code=400,
            detail="Required level must be between 1 and 5."
        )

    project = (
        db.query(Project)
        .filter(Project.id == data.project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    skill = (
        db.query(Skill)
        .filter(Skill.id == data.skill_id)
        .first()
    )

    if skill is None:
        raise HTTPException(
            status_code=404,
            detail="Skill not found."
        )

    existing_project_skill = (
        db.query(ProjectSkill)
        .filter(
            ProjectSkill.project_id == data.project_id,
            ProjectSkill.skill_id == data.skill_id
        )
        .first()
    )

    if existing_project_skill:
        raise HTTPException(
            status_code=409,
            detail="This skill is already added to this project."
        )

    new_project_skill = ProjectSkill(
        project_id=data.project_id,
        skill_id=data.skill_id,
        required_level=data.required_level
    )

    try:
        db.add(new_project_skill)
        db.commit()
        db.refresh(new_project_skill)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This skill is already added to this project."
        )

    return new_project_skill


def add_skill_to_my_project(
    db: Session,
    project_id: int,
    data: ProjectSkillCreate,
    user_id: int
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    if project.creator_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this project"
        )

    data.project_id = project_id
    return add_skill_to_project(db, data)


def get_project_skills(
    db: Session,
    project_id: int
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    project_skills = (
        db.query(ProjectSkill)
        .filter(ProjectSkill.project_id == project_id)
        .all()
    )

    result = []

    for item in project_skills:
        result.append(
            {
                "skill": item.skill.name,
                "required_level": item.required_level
            }
        )

    return result


# ==================================================
# MATCHING
# ==================================================

def calculate_basic_match(
    db: Session,
    project_id: int,
    user_id: int,
):

    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )


    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )


    project_skills = (
        db.query(ProjectSkill)
        .filter(
            ProjectSkill.project_id == project_id
        )
        .all()
    )


    project_roles = (
        db.query(ProjectRole)
        .filter(
            ProjectRole.project_id == project_id
        )
        .all()
    )


    user_skills = (
        db.query(UserSkill)
        .filter(
            UserSkill.user_id == user_id
        )
        .all()
    )


    user_roles = (
        db.query(UserRole)
        .filter(
            UserRole.user_id == user_id
        )
        .all()
    )


    user_skill_map = {
        item.skill_id:item.level
        for item in user_skills
    }


    user_role_map = {
        item.role_id:item.level
        for item in user_roles
    }


    matched_skills = []
    missing_skills = []


    skill_score = 0


    for skill in project_skills:

        level = user_skill_map.get(
            skill.skill_id
        )


        if level:

            ratio = min(
                level / skill.required_level,
                1
            )

            skill_score += ratio


            matched_skills.append(
                skill.skill.name
            )

        else:

            missing_skills.append(
                skill.skill.name
            )


    if project_skills:

        skill_fit = round(
            skill_score /
            len(project_skills)
            *
            100
        )

    else:

        skill_fit = 0



    recommended_role = None

    role_fit = 0


    best_role_score = 0


    for role in project_roles:

        user_level = user_role_map.get(
            role.role_id
        )


        if user_level:

            current_score = min(
                user_level /
                role.required_level,
                1
            )


            if current_score > best_role_score:

                best_role_score = current_score

                recommended_role = role.role.name



    role_fit = round(
        best_role_score * 100
    )



    specialization = 0


    # aynı alanda birden fazla skill
    if len(matched_skills) >= 2:

        specialization += 50


    # ekstra skill bonusu
    if len(user_skills) >= 3:

        specialization += 25


    # rol uyumu bonusu
    if recommended_role:

        specialization += 25


    specialization = min(
        specialization,
        100
    )



    overall = round(
        skill_fit * 0.60
        +
        role_fit * 0.25
        +
        specialization * 0.15
    )



    return {

        "project_id": project.id,

        "project_title": project.title,

        "user_id": user.id,

        "user_name": user.name,


        "overall_match_percentage":
            overall,


        "skill_match_percentage":
            skill_fit,


        "role_match_percentage":
            role_fit,


        "recommended_role":
            recommended_role,


        "matched_skills":
            matched_skills,


        "low_level_skills":
            [],


        "missing_skills":
            missing_skills,


        "matched_roles":
            [
                recommended_role
            ]
            if recommended_role
            else [],


        "low_level_roles":
            [],


        "missing_roles":
            []
    }

# ==================================================
# PROJECT MATCHES
# ==================================================

def get_project_matches(
    db: Session,
    project_id: int
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    project_skills = (
        db.query(ProjectSkill)
        .filter(ProjectSkill.project_id == project_id)
        .all()
    )

    if not project_skills:
        raise HTTPException(
            status_code=400,
            detail="This project has no required skills."
        )

    users = db.query(User).all()

    results = []

    for user in users:
        match = calculate_basic_match(
            db,
            project_id,
            user.id
        )

        results.append(
            {
                "user_id": match["user_id"],
                "user_name": match["user_name"],
                "match_percentage": match["match_percentage"],
                "matched_skills": match["matched_skills"],
                "low_level_skills": match["low_level_skills"],
                "missing_skills": match["missing_skills"],
            }
        )

    results.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return results

# ==================================================
# TEAM BUILDER
# ==================================================

def build_team(
    db: Session,
    project_id: int
):

    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )


    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )


    project_skills = (
        db.query(ProjectSkill)
        .filter(
            ProjectSkill.project_id == project_id
        )
        .all()
    )


    project_roles = (
        db.query(ProjectRole)
        .filter(
            ProjectRole.project_id == project_id
        )
        .all()
    )


    if not project_skills:
        raise HTTPException(
            status_code=400,
            detail="Project has no required skills."
        )


    users = db.query(User).all()


    selected_users = []
    selected_ids = set()

    # =========================================
    # 1) ROLE BASED SELECTION
    # =========================================

    for project_role in project_roles:
        for _ in range(project_role.required_count):
            if len(selected_users) >= project.max_members:
                break

            candidates = []

            # Query all UserRole entries for this role_id
            user_roles = (
                db.query(UserRole)
                .filter(UserRole.role_id == project_role.role_id)
                .all()
            )

            for ur in user_roles:
                if ur.user_id in selected_ids:
                    continue

                if ur.level < project_role.required_level:
                    continue

                match = calculate_advanced_match(
                    db,
                    project_id,
                    ur.user_id
                )

                candidates.append(
                    (
                        ur.user,
                        match["overall_match_percentage"]
                    )
                )

            if not candidates:
                break

            candidates.sort(key=lambda x: x[1], reverse=True)

            selected_user = candidates[0][0]
            selected_users.append(selected_user)
            selected_ids.add(selected_user.id)

    # =========================================
    # 2) FILL EMPTY TEAM SLOTS
    # =========================================

    project_skill_names = {ps.skill.name for ps in project_skills}

    def get_team_covered_skills(current_users):
        covered = set()
        for ps in project_skills:
            for u in current_users:
                user_skill = (
                    db.query(UserSkill)
                    .filter(
                        UserSkill.user_id == u.id,
                        UserSkill.skill_id == ps.skill_id
                    )
                    .first()
                )
                if user_skill and user_skill.level >= ps.required_level:
                    covered.add(ps.skill.name)
                    break
        return covered

    while len(selected_users) < project.max_members:
        current_covered = get_team_covered_skills(selected_users)
        missing_skills = project_skill_names - current_covered

        candidates = []
        for user in users:
            if user.id in selected_ids:
                continue

            match = calculate_advanced_match(db, project_id, user.id)
            overall = match["overall_match_percentage"]

            if overall < 50:
                continue

            # Calculate how many of the missing skills this candidate covers
            new_skills_covered_count = 0

            user_skills = (
                db.query(UserSkill)
                .filter(UserSkill.user_id == user.id)
                .all()
            )
            for us in user_skills:
                if us.skill.name in missing_skills:
                    required_level = next(
                        (ps.required_level for ps in project_skills if ps.skill.name == us.skill.name),
                        1
                    )
                    if us.level >= required_level:
                        new_skills_covered_count += 1

            candidates.append((user, new_skills_covered_count, overall))

        if not candidates:
            break

        # Sort: new_skills_covered_count descending, overall match descending
        candidates.sort(key=lambda x: (x[1], x[2]), reverse=True)

        best_candidate = candidates[0][0]
        selected_users.append(best_candidate)
        selected_ids.add(best_candidate.id)

    # =========================================
    # 3) SKILL COVERAGE
    # =========================================

    covered_skills = []


    for project_skill in project_skills:

        for user in selected_users:


            user_skill = (
                db.query(UserSkill)
                .filter(
                    UserSkill.user_id == user.id,
                    UserSkill.skill_id == project_skill.skill_id
                )
                .first()
            )


            if user_skill:

                if user_skill.level >= project_skill.required_level:

                    covered_skills.append(
                        project_skill.skill.name
                    )

                    break


    covered_skills = list(
        set(covered_skills)
    )



    # =========================================
    # 4) SELECTED MEMBERS
    # =========================================

    selected_members = []


    for user in selected_users:


        match = calculate_advanced_match(
            db,
            project_id,
            user.id
        )


        contribution = match["matched_skills"]


        reason = (
            f"{user.name}, "
            f"{match['recommended_role']} rolü için seçildi. "
            f"Takıma katkısı: "
            f"{', '.join(contribution)}. "
            f"Proje uyumu: "
            f"%{match['overall_match_percentage']}."
        )


        selected_members.append(
            {
                "user_id": user.id,
                "user_name": user.name,
                "match_percentage":
                    match["overall_match_percentage"],
                "recommended_role":
                    match["recommended_role"],
                "contribution_skills":
                    contribution,
                "recommendation_reason":
                    reason
            }
        )



    # =========================================
    # 5) REJECTED CANDIDATES
    # =========================================

    rejected_candidates = []


    for user in users:


        if user.id in selected_ids:
            continue


        match = calculate_advanced_match(
            db,
            project_id,
            user.id
        )


        rejected_candidates.append(
            {
                "user_name": user.name,
                "reason":
                    f"{user.name}, proje gereksinimleriyle "
                    f"%{match['overall_match_percentage']} uyum sağladı."
            }
        )



    # =========================================
    # 6) MISSING SKILLS
    # =========================================

    missing_skills = []


    for skill in project_skills:


        if skill.skill.name not in covered_skills:

            missing_skills.append(
                skill.skill.name
            )



    coverage = round(
        len(covered_skills)
        /
        len(project_skills)
        *
        100
    )



    team_reason = (
        f"Bu takım proje için gerekli "
        f"{len(covered_skills)} yeteneğin "
        f"{len(project_skills)} tanesini karşılıyor."
    )
    # =========================================
    # 7) TEAM QUALITY ANALYSIS
    # =========================================

    if selected_members:

        average_match = round(
            sum(
                member["match_percentage"]
                for member in selected_members
            )
            /
            len(selected_members)
        )

    else:

        average_match = 0



    selected_roles = []


    for member in selected_members:

        if member["recommended_role"]:

            selected_roles.append(
                member["recommended_role"]
            )


    selected_roles = list(
        set(selected_roles)
    )



    if project_roles:

        role_coverage = round(
            len(selected_roles)
            /
            len(project_roles)
            *
            100
        )

    else:

        role_coverage = 0



    skill_diversity = coverage



    team_quality_score = round(
        average_match * 0.4
        +
        coverage * 0.3
        +
        role_coverage * 0.2
        +
        skill_diversity * 0.1
    )



    team_reason = (
        f"Bu takım proje için gerekli "
        f"{len(covered_skills)} yeteneğin "
        f"{len(project_skills)} tanesini karşılıyor."
    )

    return {

        "project_id":
            project.id,

        "project_title":
            project.title,

        "max_members":
            project.max_members,

        "selected_members":
            selected_members,

        "team_size":
            len(selected_members),

        "skill_coverage_percentage":
            coverage,

        "covered_skills":
            covered_skills,

        "missing_skills":
            missing_skills,

        "team_quality_score":
            team_quality_score,

        "team_analysis":
            {
                "average_match":
                    average_match,

                "skill_coverage":
                    coverage,

                "role_coverage":
                    role_coverage,

                "skill_diversity":
                    skill_diversity
            },

        "team_reason":
            team_reason,

        "rejected_candidates":
            rejected_candidates
    }

# ==================================================
# USER ROLE
# ==================================================

def add_role_to_user(
    db: Session,
    data: UserRoleCreate
):
    if data.level < 1 or data.level > 5:
        raise HTTPException(
            status_code=400,
            detail="Role level must be between 1 and 5."
        )

    user = (
        db.query(User)
        .filter(User.id == data.user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )

    role = (
        db.query(Role)
        .filter(Role.id == data.role_id)
        .first()
    )

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Role not found."
        )

    existing_user_role = (
        db.query(UserRole)
        .filter(
            UserRole.user_id == data.user_id,
            UserRole.role_id == data.role_id
        )
        .first()
    )

    if existing_user_role:
        raise HTTPException(
            status_code=409,
            detail="This role is already assigned to this user."
        )

    new_user_role = UserRole(
        user_id=data.user_id,
        role_id=data.role_id,
        level=data.level
    )

    try:
        db.add(new_user_role)
        db.commit()
        db.refresh(new_user_role)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This role is already assigned to this user."
        )

    return new_user_role


def get_user_roles(
    db: Session,
    user_id: int
):
    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )

    user_roles = (
        db.query(UserRole)
        .filter(UserRole.user_id == user_id)
        .all()
    )

    result = []

    for item in user_roles:
        result.append(
            {
                "role": item.role.name,
                "level": item.level
            }
        )

    return result


# ==================================================
# PROJECT ROLE
# ==================================================

def add_role_to_project(
    db: Session,
    data: ProjectRoleCreate
):
    if data.required_count < 1:
        raise HTTPException(
            status_code=400,
            detail="Required count must be at least 1."
        )

    if data.required_level < 1 or data.required_level > 5:
        raise HTTPException(
            status_code=400,
            detail="Required level must be between 1 and 5."
        )

    project = (
        db.query(Project)
        .filter(Project.id == data.project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    role = (
        db.query(Role)
        .filter(Role.id == data.role_id)
        .first()
    )

    if role is None:
        raise HTTPException(
            status_code=404,
            detail="Role not found."
        )

    existing_project_role = (
        db.query(ProjectRole)
        .filter(
            ProjectRole.project_id == data.project_id,
            ProjectRole.role_id == data.role_id
        )
        .first()
    )

    if existing_project_role:
        raise HTTPException(
            status_code=409,
            detail="This role is already added to this project."
        )

    new_project_role = ProjectRole(
        project_id=data.project_id,
        role_id=data.role_id,
        required_count=data.required_count,
        required_level=data.required_level
    )

    try:
        db.add(new_project_role)
        db.commit()
        db.refresh(new_project_role)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="This role is already added to this project."
        )

    return new_project_role


def add_role_to_my_project(
    db: Session,
    project_id: int,
    data: ProjectRoleCreate,
    user_id: int
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    if project.creator_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this project"
        )

    data.project_id = project_id
    return add_role_to_project(db, data)


def get_project_roles(
    db: Session,
    project_id: int
):
    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )

    project_roles = (
        db.query(ProjectRole)
        .filter(ProjectRole.project_id == project_id)
        .all()
    )

    result = []

    for item in project_roles:
        result.append(
            {
                "role": item.role.name,
                "required_count": item.required_count,
                "required_level": item.required_level
            }
        )

    return result

# ==================================================
# AUTH
# ==================================================

def login_user(
    db: Session,
    email: str,
    password: str,
):
    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password."
        )

    if user.password_hash is None:
        raise HTTPException(
            status_code=401,
            detail="This account does not have a password."
        )

    if not verify_password(
        password,
        user.password_hash,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password."
        )

    access_token = create_access_token(
        subject=str(user.id)
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }

# ==================================================
# ADVANCED MATCHING
# ==================================================
# ==================================================
# ADVANCED MATCHING
# ==================================================

def calculate_advanced_match(
    db: Session,
    project_id: int,
    user_id: int,
):

    project = (
        db.query(Project)
        .filter(Project.id == project_id)
        .first()
    )

    if project is None:
        raise HTTPException(
            status_code=404,
            detail="Project not found."
        )


    user = (
        db.query(User)
        .filter(User.id == user_id)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found."
        )


    project_skills = (
        db.query(ProjectSkill)
        .filter(
            ProjectSkill.project_id == project_id
        )
        .all()
    )


    project_roles = (
        db.query(ProjectRole)
        .filter(
            ProjectRole.project_id == project_id
        )
        .all()
    )


    user_skills = (
        db.query(UserSkill)
        .filter(
            UserSkill.user_id == user_id
        )
        .all()
    )


    user_roles = (
        db.query(UserRole)
        .filter(
            UserRole.user_id == user_id
        )
        .all()
    )


    user_skill_map = {
        item.skill_id: item.level
        for item in user_skills
    }


    user_role_map = {
        item.role_id: item.level
        for item in user_roles
    }



    # ======================================
    # 1) ROLE MATCH
    # ======================================

    recommended_role = None

    best_role_score = 0


    for project_role in project_roles:

        user_level = user_role_map.get(
            project_role.role_id
        )


        if user_level is None:
            continue


        score = min(
            user_level /
            project_role.required_level,
            1
        )


        if score > best_role_score:

            best_role_score = score

            recommended_role = (
                project_role.role.name
            )


    role_fit = round(
        best_role_score * 100
    )



    # ======================================
    # 2) ROLE BASED SKILL MATCH
    # ======================================

    matched_skills = []
    missing_skills = []

    skill_score = 0
    total_weight = 0



    for project_skill in project_skills:


        weight = 1


        if recommended_role == "AI Engineer":

            if project_skill.skill.name in [
                "Python",
                "Machine Learning",
                "Computer Vision"
            ]:
                weight = 2



        elif recommended_role == "Embedded Engineer":

            if project_skill.skill.name in [
                "C++",
                "Embedded Systems"
            ]:
                weight = 2



        elif recommended_role == "Backend Developer":

            if project_skill.skill.name in [
                "Java",
                "SQL"
            ]:
                weight = 2



        total_weight += weight



        user_level = user_skill_map.get(
            project_skill.skill_id
        )


        if user_level is None:

            missing_skills.append(
                project_skill.skill.name
            )

            continue



        ratio = min(
            user_level /
            project_skill.required_level,
            1
        )


        skill_score += (
            ratio * weight
        )


        matched_skills.append(
            project_skill.skill.name
        )



    if total_weight > 0:

        skill_fit = round(
            skill_score /
            total_weight
            *
            100
        )

    else:

        skill_fit = 0




    # ======================================
    # 3) SPECIALIZATION BONUS
    # ======================================

    specialization = 0


    if len(matched_skills) >= 2:

        specialization += 50


    if len(user_skills) >= 3:

        specialization += 25


    if recommended_role:

        specialization += 25


    specialization = min(
        specialization,
        100
    )



    # ======================================
    # FINAL SCORE
    # ======================================

    overall_percentage = round(
        skill_fit * 0.60
        +
        role_fit * 0.25
        +
        specialization * 0.15
    )



    return {

        "project_id": project.id,

        "project_title": project.title,

        "user_id": user.id,

        "user_name": user.name,


        "overall_match_percentage":
            overall_percentage,


        "skill_match_percentage":
            skill_fit,


        "role_match_percentage":
            role_fit,


        "recommended_role":
            recommended_role,


        "matched_skills":
            matched_skills,


        "low_level_skills":
            [],


        "missing_skills":
            missing_skills,


        "matched_roles":
            [
                recommended_role
            ]
            if recommended_role
            else [],


        "low_level_roles":
            [],


        "missing_roles":
            []
    }