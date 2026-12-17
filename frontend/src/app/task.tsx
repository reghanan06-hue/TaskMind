
import React, { useState } from 'react';
import {
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View,
  Alert,
} from 'react-native';
import { useRouter } from 'expo-router';
import api from '../../api/axios';

export default function Addtask() {
  const router = useRouter();

  const [title, setTitle] = useState('');
  const [status, setStatus] = useState('');
  const [user_id, setUserId] = useState('');

  const handleAddTask = async () => {
    if (!title.trim() || !status.trim() || !user_id.trim()) {
      Alert.alert('Error', 'Please fill in all fields');
      return;
    }

    try {
      const response = await api.post('/tasks/', {
        title: title.trim(),
        status: status.trim(),
        user_id: Number(user_id),
      });

      Alert.alert('Success', 'Task added successfully!');

      setTitle('');
      setStatus('');
      setUserId('');
      router.push("/dashboard");
    } catch (error: any) {
      console.log('ADD TASK ERROR:', error.response?.data || error.message);
      Alert.alert('Error', 'Could not add task');
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Add Your Task</Text>

      <TextInput
        style={styles.input}
        placeholder="Enter your task"
        value={title}
        onChangeText={setTitle}
      />

      <TextInput
        style={styles.input}
        placeholder="Enter task status"
        value={status}
        onChangeText={setStatus}
      />

      <TextInput
        style={styles.input}
        placeholder="Enter your User ID"
        value={user_id}
        onChangeText={setUserId}
        keyboardType="numeric"
      />

      <TouchableOpacity
        onPress={handleAddTask}
        style={styles.btnRegister}
      >
        <Text style={styles.btnText}>Add Task</Text>
      </TouchableOpacity>

       <TouchableOpacity
  onPress={() => router.push('/dashboard')}
  style={styles.btnRegister}
>
  <Text style={styles.btnText}>Dashboard</Text>
</TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 25,
    justifyContent: 'center',
    backgroundColor: '#E3F2FD',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#1565C0',
    marginBottom: 30,
    textAlign: 'center',
  },
  input: {
    height: 55,
    borderWidth: 1,
    borderColor: '#90CAF9',
    borderRadius: 12,
    paddingHorizontal: 15,
    backgroundColor: '#FFFFFF',
    marginBottom: 18,
    color: '#0D47A1',
  },
  btnRegister: {
    height: 55,
    borderRadius: 12,
    backgroundColor: '#2196F3',
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom :40
  },
  btnText: {
    color: '#FFFFFF',
    fontSize: 18,
    fontWeight: 'bold',
  },
});
