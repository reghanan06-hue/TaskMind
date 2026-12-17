
from fastapi import APIRouter
from controllers import task_controller

router = APIRouter(prefix="/tasks", tags=["Tasks"])

# CREATE
router.post("/")(task_controller.create_task)

# READ ALL - Current user tasks
router.get("/")(task_controller.get_tasks)

# FILTER BY STATUS
router.get("/filter/{status}")(task_controller.get_task_status)

# READ BY ID
router.get("/{task_id}")(task_controller.get_task)

# UPDATE
router.put("/{task_id}")(task_controller.update_task)

# DELETE
router.delete("/{task_id}")(task_controller.delete_task)
