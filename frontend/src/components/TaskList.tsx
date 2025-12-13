import TaskItem from "./TaskItem";

interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
}

interface TaskListProps {
  tasks: Task[];
  onUpdate: (id: string) => void;
  onDelete: (id: string) => void;
  onComplete: (id: string) => void;
}

export default function TaskList({ tasks, onUpdate, onDelete, onComplete }: TaskListProps) {
  return (
    <div>
      {tasks.map((task) => (
        <TaskItem
          key={task.id}
          task={task}
          onUpdate={onUpdate}
          onDelete={onDelete}
          onComplete={onComplete}
        />
      ))}
    </div>
  );
}
