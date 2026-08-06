from pydantic import BaseModel, ConfigDict


# ==================================================
# USER
# ==================================================

class UserCreate(BaseModel):

    name: str

    university: str

    department: str

    email: str

    password: str



class UserResponse(BaseModel):

    id: int

    name: str

    university: str

    department: str

    email: str


    model_config = ConfigDict(from_attributes=True)


class UserProfileSkillResponse(BaseModel):
    skill: str
    level: int


class UserProfileRoleResponse(BaseModel):
    role: str
    level: int


class UserProfileResponse(BaseModel):
    id: int
    name: str
    university: str
    department: str
    email: str
    skills: list[UserProfileSkillResponse]
    roles: list[UserProfileRoleResponse]

    model_config = ConfigDict(from_attributes=True)



# ==================================================
# AUTH
# ==================================================

class LoginRequest(BaseModel):

    email: str

    password: str



class TokenResponse(BaseModel):

    access_token: str

    token_type: str



# ==================================================
# SKILL
# ==================================================

class SkillCreate(BaseModel):

    name: str



class SkillResponse(BaseModel):

    id: int

    name: str


    model_config = ConfigDict(from_attributes=True)



# ==================================================
# USER SKILL
# ==================================================

class UserSkillCreate(BaseModel):

    user_id: int | None = None

    skill_id: int

    level: int



class UserSkillResponse(BaseModel):

    skill: str

    level: int



# ==================================================
# PROJECT
# ==================================================

class ProjectCreate(BaseModel):

    title: str

    description: str

    max_members: int



class ProjectResponse(BaseModel):

    id: int

    title: str

    description: str

    max_members: int


    model_config = ConfigDict(from_attributes=True)



class MyProjectResponse(BaseModel):

    id: int

    title: str

    description: str

    max_members: int


    model_config = ConfigDict(from_attributes=True)



# ==================================================
# PROJECT SKILL
# ==================================================

class ProjectSkillCreate(BaseModel):

    project_id: int | None = None

    skill_id: int

    required_level: int



class ProjectSkillResponse(BaseModel):

    skill: str

    required_level: int



# ==================================================
# MATCHING
# ==================================================

class MatchResponse(BaseModel):

    project_id: int

    project_title: str

    user_id: int

    user_name: str

    match_percentage: int

    matched_skills: list[str]

    low_level_skills: list[str]

    missing_skills: list[str]



# ==================================================
# PROJECT MATCHES
# ==================================================

class UserMatchResponse(BaseModel):

    user_id: int

    user_name: str

    match_percentage: int

    matched_skills: list[str]

    low_level_skills: list[str]

    missing_skills: list[str]



# ==================================================
# TEAM BUILDER
# ==================================================

class TeamMemberResponse(BaseModel):

    user_id: int

    user_name: str

    match_percentage: int

    recommended_role: str | None

    contribution_skills: list[str]

    recommendation_reason: str



class RejectedCandidateResponse(BaseModel):

    user_name: str

    reason: str



class TeamAnalysisResponse(BaseModel):

    average_match: int

    skill_coverage: int

    role_coverage: int

    skill_diversity: int



class BuildTeamResponse(BaseModel):

    project_id: int

    project_title: str

    max_members: int


    selected_members: list[TeamMemberResponse]


    team_size: int


    skill_coverage_percentage: int


    covered_skills: list[str]

    missing_skills: list[str]


    team_quality_score: int


    team_analysis: TeamAnalysisResponse


    team_reason: str


    rejected_candidates: list[RejectedCandidateResponse]



# ==================================================
# ROLE
# ==================================================

class RoleCreate(BaseModel):

    name: str



class RoleResponse(BaseModel):

    id: int

    name: str


    model_config = ConfigDict(from_attributes=True)



# ==================================================
# USER ROLE
# ==================================================

class UserRoleCreate(BaseModel):

    user_id: int | None = None

    role_id: int

    level: int



class UserRoleResponse(BaseModel):

    role: str

    level: int



# ==================================================
# PROJECT ROLE
# ==================================================

class ProjectRoleCreate(BaseModel):

    project_id: int | None = None

    role_id: int

    required_count: int

    required_level: int



class ProjectRoleResponse(BaseModel):

    role: str

    required_count: int

    required_level: int



# ==================================================
# ADVANCED MATCHING
# ==================================================

class AdvancedMatchResponse(BaseModel):

    project_id: int

    project_title: str


    user_id: int

    user_name: str


    overall_match_percentage: int

    skill_match_percentage: int

    role_match_percentage: int


    recommended_role: str | None


    matched_skills: list[str]

    low_level_skills: list[str]

    missing_skills: list[str]


    matched_roles: list[str]

    low_level_roles: list[str]

    missing_roles: list[str]