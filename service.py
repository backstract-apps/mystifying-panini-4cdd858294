from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_orders(db: Session):

    query = db.query(models.Orders)

    orders_all = query.all()
    orders_all = (
        [new_data.to_dict() for new_data in orders_all] if orders_all else orders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_all": orders_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_products_id(db: Session, id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_products_id(db: Session, id: int):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    order_items_one = query.first()

    order_items_one = (
        (
            order_items_one.to_dict()
            if hasattr(order_items_one, "to_dict")
            else vars(order_items_one)
        )
        if order_items_one
        else order_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_one": order_items_one},
    }
    return res


async def post_order_items(db: Session, raw_data: schemas.PostOrderItems):
    order_id: int = raw_data.order_id
    product_id: int = raw_data.product_id
    variant_size: str = raw_data.variant_size
    quantity: int = raw_data.quantity
    price_at_purchase: float = raw_data.price_at_purchase

    record_to_be_added = {
        "order_id": order_id,
        "quantity": quantity,
        "product_id": product_id,
        "variant_size": variant_size,
        "price_at_purchase": price_at_purchase,
    }
    new_order_items = models.OrderItems(**record_to_be_added)
    db.add(new_order_items)
    db.commit()
    # db.refresh(new_order_items)
    order_items_inserted_record = new_order_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_inserted_record": order_items_inserted_record},
    }
    return res


async def post_products(db: Session, raw_data: schemas.PostProducts):
    name: str = raw_data.name
    sku: str = raw_data.sku
    base_price: float = raw_data.base_price
    category_name: str = raw_data.category_name
    fabric: str = raw_data.fabric

    record_to_be_added = {
        "sku": sku,
        "name": name,
        "fabric": fabric,
        "base_price": base_price,
        "category_name": category_name,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    # db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def delete_order_items_id(db: Session, id: int):

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        order_items_deleted = record_to_delete.to_dict()
    else:
        order_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_deleted": order_items_deleted},
    }
    return res


async def post_orders(db: Session, raw_data: schemas.PostOrders):
    user_id: int = raw_data.user_id
    total_amount: float = raw_data.total_amount
    status: str = raw_data.status
    shipping_address_json: str = raw_data.shipping_address_json
    order_date_dt: str = convert_to_datetime(raw_data.order_date_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "total_amount": total_amount,
        "order_date_dt": order_date_dt,
        "shipping_address_json": shipping_address_json,
    }
    new_orders = models.Orders(**record_to_be_added)
    db.add(new_orders)
    db.commit()
    # db.refresh(new_orders)
    orders_inserted_record = new_orders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_inserted_record": orders_inserted_record},
    }
    return res


async def put_orders_id(db: Session, raw_data: schemas.PutOrdersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    total_amount: float = raw_data.total_amount
    status: str = raw_data.status
    shipping_address_json: str = raw_data.shipping_address_json
    order_date_dt: str = convert_to_datetime(raw_data.order_date_dt)

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))
    orders_edited_record = query.first()

    if orders_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "total_amount": total_amount,
            "order_date_dt": order_date_dt,
            "shipping_address_json": shipping_address_json,
        }.items():
            setattr(orders_edited_record, key, value)

        db.commit()

        # db.refresh(orders_edited_record)

        orders_edited_record = (
            orders_edited_record.to_dict()
            if hasattr(orders_edited_record, "to_dict")
            else vars(orders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_edited_record": orders_edited_record},
    }
    return res


async def delete_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        orders_deleted = record_to_delete.to_dict()
    else:
        orders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_deleted": orders_deleted},
    }
    return res


async def get_inventory_variants(db: Session):

    query = db.query(models.InventoryVariants)

    inventory_variants_all = query.all()
    inventory_variants_all = (
        [new_data.to_dict() for new_data in inventory_variants_all]
        if inventory_variants_all
        else inventory_variants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_variants_all": inventory_variants_all},
    }
    return res


async def get_inventory_variants_id(db: Session, id: int):

    query = db.query(models.InventoryVariants)
    query = query.filter(and_(models.InventoryVariants.id == id))

    inventory_variants_one = query.first()

    inventory_variants_one = (
        (
            inventory_variants_one.to_dict()
            if hasattr(inventory_variants_one, "to_dict")
            else vars(inventory_variants_one)
        )
        if inventory_variants_one
        else inventory_variants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_variants_one": inventory_variants_one},
    }
    return res


async def get_products(db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_order_items(db: Session):

    query = db.query(models.OrderItems)

    order_items_all = query.all()
    order_items_all = (
        [new_data.to_dict() for new_data in order_items_all]
        if order_items_all
        else order_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_all": order_items_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_orders_id(db: Session, id: int):

    query = db.query(models.Orders)
    query = query.filter(and_(models.Orders.id == id))

    orders_one = query.first()

    orders_one = (
        (orders_one.to_dict() if hasattr(orders_one, "to_dict") else vars(orders_one))
        if orders_one
        else orders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"orders_one": orders_one},
    }
    return res


async def post_inventory_variants(db: Session, raw_data: schemas.PostInventoryVariants):
    product_id: int = raw_data.product_id
    size: str = raw_data.size
    color: str = raw_data.color
    stock_level: int = raw_data.stock_level
    is_available: int = raw_data.is_available

    record_to_be_added = {
        "size": size,
        "color": color,
        "product_id": product_id,
        "stock_level": stock_level,
        "is_available": is_available,
    }
    new_inventory_variants = models.InventoryVariants(**record_to_be_added)
    db.add(new_inventory_variants)
    db.commit()
    # db.refresh(new_inventory_variants)
    inventory_variants_inserted_record = new_inventory_variants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "inventory_variants_inserted_record": inventory_variants_inserted_record
        },
    }
    return res


async def put_order_items_id(db: Session, raw_data: schemas.PutOrderItemsId):
    id: int = raw_data.id
    order_id: int = raw_data.order_id
    product_id: int = raw_data.product_id
    variant_size: str = raw_data.variant_size
    quantity: int = raw_data.quantity
    price_at_purchase: float = raw_data.price_at_purchase

    query = db.query(models.OrderItems)
    query = query.filter(and_(models.OrderItems.id == id))
    order_items_edited_record = query.first()

    if order_items_edited_record:
        for key, value in {
            "id": id,
            "order_id": order_id,
            "quantity": quantity,
            "product_id": product_id,
            "variant_size": variant_size,
            "price_at_purchase": price_at_purchase,
        }.items():
            setattr(order_items_edited_record, key, value)

        db.commit()

        # db.refresh(order_items_edited_record)

        order_items_edited_record = (
            order_items_edited_record.to_dict()
            if hasattr(order_items_edited_record, "to_dict")
            else vars(order_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"order_items_edited_record": order_items_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def put_products_id(db: Session, raw_data: schemas.PutProductsId):
    id: int = raw_data.id
    name: str = raw_data.name
    sku: str = raw_data.sku
    base_price: float = raw_data.base_price
    category_name: str = raw_data.category_name
    fabric: str = raw_data.fabric

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "sku": sku,
            "name": name,
            "fabric": fabric,
            "base_price": base_price,
            "category_name": category_name,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        # db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def put_inventory_variants_id(
    db: Session, raw_data: schemas.PutInventoryVariantsId
):
    id: int = raw_data.id
    product_id: int = raw_data.product_id
    size: str = raw_data.size
    color: str = raw_data.color
    stock_level: int = raw_data.stock_level
    is_available: int = raw_data.is_available

    query = db.query(models.InventoryVariants)
    query = query.filter(and_(models.InventoryVariants.id == id))
    inventory_variants_edited_record = query.first()

    if inventory_variants_edited_record:
        for key, value in {
            "id": id,
            "size": size,
            "color": color,
            "product_id": product_id,
            "stock_level": stock_level,
            "is_available": is_available,
        }.items():
            setattr(inventory_variants_edited_record, key, value)

        db.commit()

        # db.refresh(inventory_variants_edited_record)

        inventory_variants_edited_record = (
            inventory_variants_edited_record.to_dict()
            if hasattr(inventory_variants_edited_record, "to_dict")
            else vars(inventory_variants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_variants_edited_record": inventory_variants_edited_record},
    }
    return res


async def delete_inventory_variants_id(db: Session, id: int):

    query = db.query(models.InventoryVariants)
    query = query.filter(and_(models.InventoryVariants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inventory_variants_deleted = record_to_delete.to_dict()
    else:
        inventory_variants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inventory_variants_deleted": inventory_variants_deleted},
    }
    return res
