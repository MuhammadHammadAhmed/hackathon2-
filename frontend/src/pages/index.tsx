import { useEffect, useState } from "react";
import ProtectedLayout from "../components/ProtectedLayout";
import TaskForm from "../components/TaskForm";
import TaskList from "../components/TaskList";
import { useUser } from "../context/UserProvider";
import { createTask, getTasks, deleteTask, completeTask, updateTask } from "../services/api";

interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
}

export default function Home() {
  const { user } = useUser();
  const [tasks, setTasks] = useState<Task[]>([]);

  useEffect(() => {
    if (user) {
      getTasks(user.id).then(setTasks);
    }
  }, [user]);

  const handleCreateTask = async (title: string, description: string) => {
    if (user) {
      const newTask = await createTask(user.id, title, description);
      setTasks([...tasks, newTask]);
    }
  };

  const handleDeleteTask = async (taskId: string) => {
    if (user) {
      await deleteTask(user.id, taskId);
      setTasks(tasks.filter((task) => task.id !== taskId));
    }
  };

  const handleCompleteTask = async (taskId: string) => {
    if (user) {
      const updatedTask = await completeTask(user.id, taskId);
      setTasks(tasks.map((task) => (task.id === taskId ? updatedTask : task)));
    }
  };
  
  const handleUpdateTask = async (taskId: string, title: string, description: string) => {
    if (user) {
      const updatedTask = await updateTask(user.id, taskId, title, description);
      setTasks(tasks.map((task) => (task.id === taskId ? updatedTask : task)));
    }
  };

  return (
    <ProtectedLayout>
      <div>
        <h1>Todo App</h1>
        <TaskForm onSubmit={handleCreateTask} />
        <TaskList tasks={tasks} onDelete={handleDeleteTask} onComplete={handleCompleteTask} onUpdate={handleUpdateTask} />
      </div>
    </ProtectedLayout>
  );
}
