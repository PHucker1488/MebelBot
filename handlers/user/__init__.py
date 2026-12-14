from aiogram import Router
from handlers.user.start_handler import router as start_router
from handlers.user.catalog_handler import router as catalog_router
from handlers.user.info_handler import router as info_router
from handlers.user.cooperation_handler import router as cooperation_router

user_router = Router(name="user_router")
user_router.include_routers(
    start_router,
    catalog_router,
    info_router,
    cooperation_router,
)

__all__ = ["user_router"]
