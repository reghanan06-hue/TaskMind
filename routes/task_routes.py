# from fastapi import APIRouter
# from schemas.task_schema import TaskCreate, TaskUpdate
# from data.task_data import tasks

# router = APIRouter(prefix="/tasks", tags=["Tasks"])


# # CREATE
# @router.post("/")
# def create_task(task: TaskCreate):

#     new_task = {
#         "id": max([t["id"] for t in tasks], default=0) + 1,
#         "title": task.title,
#         "status": task.status,
#         "idUser": task.idUser
#     }

#     tasks.append(new_task)

#     return {
#         "message": "Task created successfully",
#         "task": new_task
#     }


# # READ ALL
# @router.get("/")
# def get_tasks():
#     return tasks


# # READ BY ID
# @router.get("/{task_id}")
# def get_task(task_id: int):

#     for task in tasks:
#         if task["id"] == task_id:
#             return task

#     return {"message": "Task not found"}


# # FILTER BY STATUS
# @router.get("/filter/{status}")
# def get_tasks_status(status: str):

#     result = [
#         task for task in tasks
#         if task["status"] == status
#     ]

#     return result


# # UPDATE
# @router.put("/{task_id}")
# def update_task(task_id: int, updated_task: TaskUpdate):

#     for task in tasks:
#         if task["id"] == task_id:

#             task["title"] = updated_task.title
#             task["status"] = updated_task.status
#             task["idUser"] = updated_task.idUser

#             return {
#                 "message": "Task updated successfully",
#                 "task": task
#             }

#     return {"message": "Task not found"}


# # DELETE
# @router.delete("/{task_id}")
# def delete_task(task_id: int):

#     for task in tasks:
#         if task["id"] == task_id:

#             tasks.remove(task)

#             return {"message": "Task deleted successfully"}

#     return {"message": "Task not found"}

from fastapi import APIRouter
from controllers import task_controller

router = APIRouter(prefix="/tasks", tags=["Tasks"])

router.post("/")(task_controller.create_task)
router.get("/")(task_controller.get_tasks)
router.get("/{task_id}")(task_controller.get_task)
router.get("/filter/{status}")(task_controller.get_task_status)
router.put("/{task_id}")(task_controller.update_task)
router.delete("/{task_id}")(task_controller.delete_task)