from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    sku: Optional[str]=None
    base_price: Optional[float]=None
    category_name: Optional[str]=None
    fabric: Optional[str]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    sku: Optional[str]=None
    base_price: Optional[float]=None
    category_name: Optional[str]=None
    fabric: Optional[str]=None
    class Config:
        from_attributes = True


class InventoryVariants(BaseModel):
    product_id: Optional[int]=None
    size: Optional[str]=None
    color: Optional[str]=None
    stock_level: Optional[int]=None
    is_available: Optional[int]=None


class ReadInventoryVariants(BaseModel):
    product_id: Optional[int]=None
    size: Optional[str]=None
    color: Optional[str]=None
    stock_level: Optional[int]=None
    is_available: Optional[int]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    order_date_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    order_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    variant_size: Optional[str]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[float]=None


class ReadOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    variant_size: Optional[str]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[float]=None
    class Config:
        from_attributes = True




class PostOrderItems(BaseModel):
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    variant_size: Optional[str]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: Optional[str]=None
    sku: Optional[str]=None
    base_price: Optional[Any]=None
    category_name: Optional[str]=None
    fabric: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[int]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    order_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    shipping_address_json: Optional[str]=None
    order_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInventoryVariants(BaseModel):
    product_id: Optional[int]=None
    size: Optional[str]=None
    color: Optional[str]=None
    stock_level: Optional[int]=None
    is_available: Optional[int]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: int = Field(...)
    order_id: Optional[int]=None
    product_id: Optional[int]=None
    variant_size: Optional[str]=None
    quantity: Optional[int]=None
    price_at_purchase: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    sku: Optional[str]=None
    base_price: Optional[Any]=None
    category_name: Optional[str]=None
    fabric: Optional[str]=None

    class Config:
        from_attributes = True



class PutInventoryVariantsId(BaseModel):
    id: int = Field(...)
    product_id: Optional[int]=None
    size: Optional[str]=None
    color: Optional[str]=None
    stock_level: Optional[int]=None
    is_available: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInventoryVariantsIdQueryParams(BaseModel):
    """Query parameter validation for get_inventory_variants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInventoryVariantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_inventory_variants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
