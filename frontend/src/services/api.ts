const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL;

const getAuthToken = () => {
  // This is a placeholder. In a real app, you would get the token from your auth provider.
  return "your_jwt_token";
};

export const getTasks = async (userId: string) => {
  const response = await fetch(`${API_BASE_URL}/api/${userId}/tasks`, {
    headers: {
      Authorization: `Bearer ${getAuthToken()}`,
    },
  });
  return response.json();
};

export const createTask = async (userId: string, title: string, description: string) => {
  const response = await fetch(`${API_BASE_URL}/api/${userId}/tasks`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${getAuthToken()}`,
    },
    body: JSON.stringify({ title, description }),
  });
  return response.json();
};

export const updateTask = async (userId: string, taskId: string, title: string, description: string) => {
  const response = await fetch(`${API_BASE_URL}/api/${userId}/tasks/${taskId}`, {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${getAuthToken()}`,
    },
    body: JSON.stringify({ title, description }),
  });
  return response.json();
};

export const deleteTask = async (userId: string, taskId: string) => {
  await fetch(`${API_BASE_URL}/api/${userId}/tasks/${taskId}`, {
    method: "DELETE",
    headers: {
      Authorization: `Bearer ${getAuthToken()}`,
    },
  });
};

export const completeTask = async (userId: string, taskId: string) => {
  const response = await fetch(`${API_BASE_URL}/api/${userId}/tasks/${taskId}/complete`, {
    method: "PATCH",
    headers: {
      Authorization: `Bearer ${getAuthToken()}`,
    },
  });
  return response.json();
};
