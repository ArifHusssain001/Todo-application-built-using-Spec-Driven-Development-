"""Quick verification test for submission"""
from src.task_manager import TaskManager

def test_all_features():
    """Verify all Phase I features work"""
    tm = TaskManager()
    
    # ✅ Add task works
    task1 = tm.add_task("Test Task", "Description")
    assert task1.title == "Test Task"
    print("✅ Add task works")
    
    # ✅ View empty list message (tested with new manager)
    tm2 = TaskManager()
    tasks = tm2.get_all_tasks()
    assert len(tasks) == 0
    print("✅ View empty list works")
    
    # ✅ Update task
    updated = tm.update_task(task1.id, "Updated Title", "Updated Desc")
    assert updated.title == "Updated Title"
    print("✅ Update task works")
    
    # ✅ Update wrong ID error
    try:
        tm.update_task(99999, "Fail", "Fail")
        assert False, "Should have raised error"
    except (ValueError, KeyError) as e:
        assert "not found" in str(e).lower()
        print("✅ Update wrong ID error works")
    
    # ✅ Delete wrong ID error
    try:
        tm.delete_task(99999)
        assert False, "Should have raised error"
    except (ValueError, KeyError) as e:
        assert "not found" in str(e).lower()
        print("✅ Delete wrong ID error works")
    
    # ✅ Mark complete toggle
    assert not task1.completed
    toggled = tm.toggle_complete(task1.id)
    assert toggled.completed
    toggled_again = tm.toggle_complete(task1.id)
    assert not toggled_again.completed
    print("✅ Mark complete toggle works")
    
    # ✅ Delete task
    tm.delete_task(task1.id)
    assert len(tm.get_all_tasks()) == 0
    print("✅ Delete task works")
    
    print("\n🎉 ALL CHECKS PASSED - SUBMISSION READY!")

if __name__ == "__main__":
    test_all_features()
