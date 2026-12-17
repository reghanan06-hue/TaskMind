
import api from './axios';

export const loginUser = async (
  email: string,
  password: string
) => {
  const response = await api.post('/users/login', {
    email: email.trim(),
    password,
  });

  console.log('LOGIN RESPONSE:', response.status, response.data);

  return response.data;
};



export const registerUser = async (
  name: string,
  email: string,
  password: string,
  age: number
) => {
  const response = await api.post('/users/', {
    name: name.trim(),
    email: email.trim(),
    password: password,
    age: age,
  });

  return response.data;
};
