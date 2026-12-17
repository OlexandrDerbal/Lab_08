from sqlalchemy.orm import Session, sessionmaker

from domain_app.models import InsufficientStock

from .repositories import ProductRepository


def purchase_product(factory: sessionmaker[Session], code: int, units: int) -> int:
    if type(code) is not int or code <= 0:
        raise ValueError("Хибний код товару")
    with factory() as session:
        repo = ProductRepository(session)
        try:
            remaining = repo.decrease(code, units)
            if remaining is None:
                repo.get(code)  # відрізняємо відсутній код від нестачі
                raise InsufficientStock("Недостатньо товару")
            session.commit()
            return remaining
        except Exception:
            session.rollback()
            raise
