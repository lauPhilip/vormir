from tasks import Task

def test_work_brings_a_task_closer_to_done():
    task = Task(kind="harvest", target=(4,7), work_left=3)
    task.work()
    assert task.work_left == 2
    assert not task.is_done