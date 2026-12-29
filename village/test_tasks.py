from tasks import Task

def test_work_brings_a_task_closer_to_done():
    task = Task(kind="harvest", target=(4,7), work_left=3)
    task.work()
    assert task.work_left == 2
    assert not task.is_done
    
def test_task_is_done_when_no_work_is_left():
    task = Task(kind="harvest", target=(4,7), work_left=1)
    task.work()
    assert task.is_done
    
def test_finished_task_stays_done_when_worked_again():
    task = Task(kind="harvest", target=(4,7), work_left=1)
    task.work()
    task.work()
    assert task.is_done