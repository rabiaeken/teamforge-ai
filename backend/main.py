from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from fastapi.middleware.cors import CORSMiddleware

import crud

from auth import get_current_admin, get_current_user
from database import SessionLocal
from models import User

from schemas import (
    AdvancedMatchResponse,
    BuildTeamResponse,
    LoginRequest,
    MatchResponse,
    MyProjectResponse,
    ProjectCreate,
    ProjectResponse,
    ProjectRoleCreate,
    ProjectRoleResponse,
    ProjectSkillCreate,
    ProjectSkillResponse,
    RoleCreate,
    RoleResponse,
    SkillCreate,
    SkillResponse,
    TokenResponse,
    UserCreate,
    UserMatchResponse,
    UserProfileResponse,
    UserResponse,
    UserRoleCreate,
    UserRoleResponse,
    UserSkillCreate,
    UserSkillResponse,
)


app = FastAPI(
    title="TeamForge AI",
    description="AI Powered Team Builder",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()



@app.get("/")
def home():

    return {
        "message": "Welcome to TeamForge AI 🚀"
    }



# ==================================================
# AUTH
# ==================================================

@app.post(
    "/login",
    response_model=TokenResponse
)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db)
):

    return crud.login_user(
        db,
        data.email,
        data.password
    )



@app.get(
    "/me",
    response_model=UserResponse
)
def get_me(
    current_user: User = Depends(get_current_user)
):

    return current_user



# ==================================================
# USER
# ==================================================

@app.post(
    "/register",
    response_model=UserResponse
)
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    return crud.create_user(
        db,
        user
    )



@app.get(
    "/users",
    response_model=list[UserResponse]
)
def get_users(db: Session = Depends(get_db)):

    return crud.get_users(db)



@app.get(
    "/profile",
    response_model=UserProfileResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return crud.get_user_profile(db, current_user.id)



@app.get(
    "/users/{user_id}/profile",
    response_model=UserProfileResponse
)
def get_user_profile(
    user_id: int,
    db: Session = Depends(get_db)
):

    return crud.get_user_profile(db, user_id)



@app.post(
    "/profile/skills"
)
def add_skill_to_current_user(
    data: UserSkillCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return crud.add_skill_to_current_user(db, current_user.id, data)



@app.post(
    "/profile/roles"
)
def add_role_to_current_user(
    data: UserRoleCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return crud.add_role_to_current_user(db, current_user.id, data)



@app.get(
    "/users/{user_id}/skills",
    response_model=list[UserSkillResponse]
)
def get_user_skills(
    user_id:int,
    db:Session = Depends(get_db)
):

    return crud.get_user_skills(
        db,
        user_id
    )



@app.get(
    "/users/{user_id}/roles",
    response_model=list[UserRoleResponse]
)
def get_user_roles(
    user_id:int,
    db:Session = Depends(get_db)
):

    return crud.get_user_roles(
        db,
        user_id
    )



# ==================================================
# SKILL
# ==================================================

@app.post(
    "/skills",
    response_model=SkillResponse
)
def create_skill(
    skill:SkillCreate,
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_admin)
):

    return crud.create_skill(
        db,
        skill
    )



@app.get(
    "/skills",
    response_model=list[SkillResponse]
)
def get_skills(
    db:Session = Depends(get_db)
):

    return crud.get_skills(db)



# ==================================================
# ROLE
# ==================================================

@app.post(
    "/roles",
    response_model=RoleResponse
)
def create_role(
    role:RoleCreate,
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_admin)
):

    return crud.create_role(
        db,
        role
    )



@app.get(
    "/roles",
    response_model=list[RoleResponse]
)
def get_roles(
    db:Session = Depends(get_db)
):

    return crud.get_roles(db)



# ==================================================
# USER SKILL
# ==================================================

@app.post(
    "/user-skills"
)
def add_skill_to_user(
    data:UserSkillCreate,
    db:Session = Depends(get_db)
):

    return crud.add_skill_to_user(
        db,
        data
    )



# ==================================================
# USER ROLE
# ==================================================

@app.post(
    "/user-roles"
)
def add_role_to_user(
    data:UserRoleCreate,
    db:Session = Depends(get_db)
):

    return crud.add_role_to_user(
        db,
        data
    )



# ==================================================
# PROJECT
# ==================================================

@app.post(
    "/projects",
    response_model=ProjectResponse
)
def create_project(
    project:ProjectCreate,
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_admin)
):

    return crud.create_project(
        db,
        project
    )



@app.get(
    "/projects",
    response_model=list[ProjectResponse]
)
def get_projects(
    db:Session = Depends(get_db)
):

    return crud.get_projects(db)



@app.post(
    "/my-projects",
    response_model=MyProjectResponse
)
def create_my_project(
    project: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return crud.create_user_project(
        db,
        project,
        current_user.id
    )



@app.get(
    "/my-projects",
    response_model=list[MyProjectResponse]
)
def get_my_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return crud.get_my_projects(
        db,
        current_user.id
    )



@app.post(
    "/my-projects/{project_id}/skills"
)
def add_skill_to_my_project(
    project_id: int,
    data: ProjectSkillCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return crud.add_skill_to_my_project(
        db,
        project_id,
        data,
        current_user.id
    )



@app.post(
    "/my-projects/{project_id}/roles"
)
def add_role_to_my_project(
    project_id: int,
    data: ProjectRoleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return crud.add_role_to_my_project(
        db,
        project_id,
        data,
        current_user.id
    )



@app.get(
    "/projects/{project_id}/skills",
    response_model=list[ProjectSkillResponse]
)
def get_project_skills(
    project_id:int,
    db:Session = Depends(get_db)
):

    return crud.get_project_skills(
        db,
        project_id
    )



@app.get(
    "/projects/{project_id}/roles",
    response_model=list[ProjectRoleResponse]
)
def get_project_roles(
    project_id:int,
    db:Session = Depends(get_db)
):

    return crud.get_project_roles(
        db,
        project_id
    )



# ==================================================
# PROJECT SKILL
# ==================================================

@app.post(
    "/project-skills"
)
def add_skill_to_project(
    data:ProjectSkillCreate,
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_admin)
):

    return crud.add_skill_to_project(
        db,
        data
    )



# ==================================================
# PROJECT ROLE
# ==================================================

@app.post(
    "/project-roles"
)
def add_role_to_project(
    data:ProjectRoleCreate,
    db:Session = Depends(get_db),
    current_user:User = Depends(get_current_admin)
):

    return crud.add_role_to_project(
        db,
        data
    )



# ==================================================
# PROJECT MATCHING
# ==================================================

@app.get(
    "/projects/{project_id}/matches",
    response_model=list[UserMatchResponse]
)
def project_matches(
    project_id:int,
    db:Session = Depends(get_db)
):

    return crud.get_project_matches(
        db,
        project_id
    )



# ==================================================
# TEAM BUILDER
# ==================================================

@app.get(
    "/projects/{project_id}/build-team",
    response_model=BuildTeamResponse
)
def build_team(
    project_id:int,
    db:Session = Depends(get_db)
):

    return crud.build_team(
        db,
        project_id
    )



# ==================================================
# BASIC MATCHING
# ==================================================

@app.get(
    "/matching/{project_id}/{user_id}",
    response_model=MatchResponse
)
def calculate_match(
    project_id:int,
    user_id:int,
    db:Session = Depends(get_db)
):

    return crud.calculate_basic_match(
        db,
        project_id,
        user_id
    )



# ==================================================
# ADVANCED MATCHING
# ==================================================

@app.get(
    "/advanced-matching/{project_id}/{user_id}",
    response_model=AdvancedMatchResponse
)
def advanced_matching(
    project_id:int,
    user_id:int,
    db:Session = Depends(get_db)
):

    return crud.calculate_advanced_match(
        db,
        project_id,
        user_id
    )