from fastapi import APIRouter

from controllers import profile_controller

router = APIRouter(
    prefix="/profiles",
    tags=["Profiles"]
)

router.post("/")(profile_controller.create)
router.get("/{profile_id}")(profile_controller.read_profile)
router.put("/{profile_id}")(profile_controller.edit_profile)
router.delete("/{profile_id}")(profile_controller.remove_profile)