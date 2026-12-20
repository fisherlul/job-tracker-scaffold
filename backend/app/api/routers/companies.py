from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.api.deps import CurrentUser, DbSession
from app.models import Application, Company
from app.schemas.company import CompanyCreate, CompanyRead, CompanyUpdate

router = APIRouter(prefix="/companies", tags=["companies"])

DUPLICATE = "You already have a company with this name"


def get_owned_company(db: DbSession, user: CurrentUser, company_id: int) -> Company:
    company = db.scalar(select(Company).where(Company.id == company_id, Company.user_id == user.id))
    if company is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Company not found")
    return company


@router.get("", response_model=list[CompanyRead])
def list_companies(
    db: DbSession,
    user: CurrentUser,
    q: str | None = None,
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    stmt = select(Company).where(Company.user_id == user.id)
    if q:
        stmt = stmt.where(Company.name.ilike(f"%{q}%"))
    stmt = stmt.order_by(Company.name).limit(limit).offset(offset)
    return db.scalars(stmt).all()


@router.post("", response_model=CompanyRead, status_code=status.HTTP_201_CREATED)
def create_company(payload: CompanyCreate, db: DbSession, user: CurrentUser):
    company = Company(**payload.model_dump(), user_id=user.id)
    db.add(company)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, DUPLICATE) from None
    return company


@router.get("/{company_id}", response_model=CompanyRead)
def read_company(company_id: int, db: DbSession, user: CurrentUser):
    return get_owned_company(db, user, company_id)


@router.patch("/{company_id}", response_model=CompanyRead)
def update_company(company_id: int, payload: CompanyUpdate, db: DbSession, user: CurrentUser):
    company = get_owned_company(db, user, company_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(company, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, DUPLICATE) from None
    return company


@router.delete("/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_company(company_id: int, db: DbSession, user: CurrentUser):
    company = get_owned_company(db, user, company_id)
    has_applications = db.scalar(select(Application.id).where(Application.company_id == company.id).limit(1))
    if has_applications:
        raise HTTPException(status.HTTP_409_CONFLICT, "Delete or move this company's applications first")
    db.delete(company)
    db.commit()