interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
}

interface TaskItemProps {
  task: Task;
  onUpdate: (id: string) => void;
  onDelete: (id: string) => void;
  onComplete: (id: string) => void;
}

export default function TaskItem({ task, onUpdate, onDelete, onComplete }: TaskItemProps) {
  return (
    <div style={{ border: "1px solid #ccc", padding: "10px", margin: "10px 0" }}>
      <h3 style={{ textDecoration: task.completed ? "line-through" : "none" }}>{task.title}</h3>
      <p>{task.description}</p>
      <button onClick={() => onUpdate(task.id)}>Edit</button>
      <button onClick={() => onDelete(task.id)}>Delete</button>
      <button onClick={() => onComplete(task.id)}>{task.completed ? "Undo" : "Complete"}</button>
    </div>
  );
}
