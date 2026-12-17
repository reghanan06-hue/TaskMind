from fastapi import APIRouter #importe la classe APIRouter.
from controllers import user_controller

router = APIRouter(prefix="/users", tags=["Users"]) 

router.post("/")(user_controller.create_user)
router.post("/login")(user_controller.login_user)
router.get("/")(user_controller.get_users)
router.get("/{user_id}")(user_controller.get_user)
router.put("/{user_id}")(user_controller.update_user)
router.delete("/{user_id}")(user_controller.delete_user)

