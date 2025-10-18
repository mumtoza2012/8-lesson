from aiogram import Router
from handler import start, user

router = Router()


def setup_message_router():
    router.include_router(start.router)
    router.include_router(user.router)

    return router