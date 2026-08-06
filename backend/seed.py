from database import SessionLocal, engine, Base
from models import (
    User,
    Skill,
    Role,
    UserSkill,
    UserRole,
    Project,
    ProjectSkill,
    ProjectRole,
)
from security import hash_password


Base.metadata.create_all(bind=engine)

db = SessionLocal()


def get_or_create(model, **kwargs):
    instance = (
        db.query(model)
        .filter_by(**kwargs)
        .first()
    )

    if instance:
        return instance

    instance = model(**kwargs)

    db.add(instance)
    db.commit()
    db.refresh(instance)

    return instance


def seed():

    # ==========================
    # SKILLS
    # ==========================

    skills = {}

    skill_names = [
        "Python",
        "C++",
        "Java",
        "React",
        "JavaScript",
        "SQL",
        "Machine Learning",
        "Embedded Systems",
        "Computer Vision"
    ]

    for name in skill_names:

        skills[name] = get_or_create(
            Skill,
            name=name
        )


    # ==========================
    # ROLES
    # ==========================

    roles = {}

    role_names = [
        "AI Engineer",
        "Backend Developer",
        "Embedded Engineer",
        "Frontend Developer",
        "Data Scientist"
    ]

    for name in role_names:

        roles[name] = get_or_create(
            Role,
            name=name
        )


    # ==========================
    # USERS
    # ==========================

    users = {}

    user_data = [

        (
            "Rabia",
            "Bilgi University",
            "Computer Engineering",
            "rabia1@test.com"
        ),

        (
            "Ali",
            "Istanbul University",
            "Computer Engineering",
            "ali@test.com"
        ),

        (
            "Mehmet",
            "YTU",
            "Computer Engineering",
            "mehmet@test.com"
        ),

        (
            "Ayse",
            "ITU",
            "Computer Engineering",
            "ayse@test.com"
        )

    ]


    for name, university, department, email in user_data:

        user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        if not user:
            user = User(
                name=name,
                university=university,
                department=department,
                email=email,
                password_hash=hash_password("123456")
            )
            db.add(user)
            db.commit()
            db.refresh(user)

        users[name] = user


    # ==========================
    # USER SKILLS
    # ==========================

    user_skills = [

        ("Rabia", "Python", 5),
        ("Rabia", "Machine Learning", 4),
        ("Rabia", "Computer Vision", 4),

        ("Ali", "C++", 5),
        ("Ali", "Embedded Systems", 5),

        ("Mehmet", "Java", 5),
        ("Mehmet", "SQL", 4),

        ("Ayse", "React", 5),
        ("Ayse", "JavaScript", 4),

    ]


    for username, skill_name, level in user_skills:

        exists = (
            db.query(UserSkill)
            .filter(
                UserSkill.user_id == users[username].id,
                UserSkill.skill_id == skills[skill_name].id
            )
            .first()
        )


        if not exists:

            db.add(
                UserSkill(
                    user_id=users[username].id,
                    skill_id=skills[skill_name].id,
                    level=level
                )
            )


    db.commit()


    # ==========================
    # USER ROLES
    # ==========================

    user_roles = [

        ("Rabia", "AI Engineer", 5),
        ("Ali", "Embedded Engineer", 5),
        ("Mehmet", "Backend Developer", 5),
        ("Ayse", "Frontend Developer", 5)

    ]


    for username, role_name, level in user_roles:

        exists = (
            db.query(UserRole)
            .filter(
                UserRole.user_id == users[username].id,
                UserRole.role_id == roles[role_name].id
            )
            .first()
        )


        if not exists:

            db.add(
                UserRole(
                    user_id=users[username].id,
                    role_id=roles[role_name].id,
                    level=level
                )
            )


    db.commit()


    # ==========================
    # PROJECT
    # ==========================

    project = (
        db.query(Project)
        .filter(Project.title == "Teknofest Drone AI")
        .first()
    )

    if not project:
        project = Project(
            title="Teknofest Drone AI",
            description="Autonomous drone AI system",
            max_members=4,
            creator_id=users["Rabia"].id
        )
        db.add(project)
        db.commit()
        db.refresh(project)


    # ==========================
    # PROJECT SKILLS
    # ==========================

    project_skills = [

        ("Python", 4),
        ("C++", 4),
        ("Java", 3),
        ("Machine Learning", 4),
        ("Embedded Systems", 4)

    ]


    for skill_name, level in project_skills:

        exists = (
            db.query(ProjectSkill)
            .filter(
                ProjectSkill.project_id == project.id,
                ProjectSkill.skill_id == skills[skill_name].id
            )
            .first()
        )


        if not exists:

            db.add(
                ProjectSkill(
                    project_id=project.id,
                    skill_id=skills[skill_name].id,
                    required_level=level
                )
            )


    # ==========================
    # PROJECT ROLES
    # ==========================

    project_roles = [

        ("AI Engineer", 1, 4),
        ("Embedded Engineer", 1, 4),
        ("Backend Developer", 1, 4)

    ]


    for role_name, count, level in project_roles:

        exists = (
            db.query(ProjectRole)
            .filter(
                ProjectRole.project_id == project.id,
                ProjectRole.role_id == roles[role_name].id
            )
            .first()
        )


        if not exists:

            db.add(
                ProjectRole(
                    project_id=project.id,
                    role_id=roles[role_name].id,
                    required_count=count,
                    required_level=level
                )
            )


    db.commit()


    print("[SUCCESS] Seed completed successfully!")


try:
    seed()

finally:
    db.close()