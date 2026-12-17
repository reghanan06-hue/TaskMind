from fastapi import APIRouter
from controllers import task_controller

router = APIRouter(prefix="/tasks", tags=["Tasks"])

router.post("/")(task_controller.create_task)
router.get("/")(task_controller.get_tasks)
router.get("/{task_id}")(task_controller.get_task)
router.get("/filter/{status}")(task_controller.get_task_status)
router.put("/{task_id}")(task_controller.update_task)
router.delete("/{task_id}")(task_controller.delete_task)