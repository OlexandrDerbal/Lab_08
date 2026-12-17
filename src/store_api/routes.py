from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request

from .schemas import Code, ProductCreate, ProductOut, ProductPatch, Purchase, Receipt, Summary
from .service import Catalog

router = APIRouter(tags=["Магазин"])


def catalog(request: Request) -> Catalog:
    return Catalog(request.app.state.factory)


Service = Annotated[Catalog, Depends(catalog)]


@router.get("/products", summary="Пошук і фільтрація товарів")
def products(service: Service, name: str = "", category: str = "",
             offset: int = Query(0, ge=0),
             limit: int = Query(20, ge=1, le=100)) -> list[ProductOut]:
    return service.search(name, category, offset, limit)


@router.get("/products/{id}", summary="Отримати товар")
def get_product(id: Code, service: Service) -> ProductOut:
    return service.get(id)


@router.post("/products", status_code=201, summary="Додати товар")
def create_product(data: ProductCreate, service: Service) -> ProductOut:
    return service.create(data)


@router.patch("/products/{id}", summary="Змінити ціну або кількість")
def update_product(id: Code, data: ProductPatch, service: Service) -> ProductOut:
    return service.patch(id, data)


@router.delete("/products/{id}", status_code=204, summary="Видалити товар")
def delete_product(id: Code, service: Service) -> None:
    service.delete(id)


@router.get("/categories/{id}/products", summary="Товари категорії")
def category_products(id: Code, service: Service) -> list[ProductOut]:
    return service.by_category(id)


@router.post("/products/{id}/purchase", summary="Купити товар")
def purchase(id: Code, data: Purchase, service: Service) -> Receipt:
    return service.buy(id, data.quantity)


@router.get("/summary", summary="Вартість запасів та найдорожчий товар")
def summary(service: Service) -> Summary:
    return service.summary()
