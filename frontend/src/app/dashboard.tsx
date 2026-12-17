import React, { useEffect, useState } from 'react';
import {
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
  FlatList,
  Image,
} from 'react-native';

import { useRouter } from 'expo-router';
import api from '../../api/axios';

export default function Dashboard() {
  const router = useRouter();

  const [tasks, setTasks] = useState<any[]>([]);
  const [selectedStatus, setSelectedStatus] = useState('all');

  // Get all tasks
  const getTasks = async () => {
    try {
      const response = await api.get('/tasks/');
      setTasks(response.data);
      setSelectedStatus('all');
    } catch (error: any) {
      console.log('GET ERROR:', error.response?.data || error.message);
    }
  };

  // Get tasks by status
  const getTasksByStatus = async (status: string) => {
    try {
      const response = await api.get(`/tasks/filter/${status}`);
      setTasks(response.data);
      setSelectedStatus(status);
    } catch (error: any) {
      console.log('FILTER ERROR:', error.response?.data || error.message);
    }
  };

  useEffect(() => {
    getTasks();
  }, []);

  return (
    <View style={styles.container}>

      {/* Header */}
      <View style={styles.header}>
        <Text style={styles.headerTitle}>TaskMind</Text>

        {/* Profile Image Button */}
        <TouchableOpacity
          onPress={() => router.push('/profile')}
          activeOpacity={0.7}
          style={styles.imageButton}
        >
          <Image
            source={require('../../assets/images/account.png')}
            style={styles.profileImage}
            resizeMode="cover"
          />
        </TouchableOpacity>
      </View>

      <Text style={styles.title}>My Tasks</Text>

      {/* Filter Buttons */}
      <View style={styles.buttonsContainer}>

        <TouchableOpacity
          style={[
            styles.button,
            selectedStatus === 'all' && styles.activeButton,
          ]}
          onPress={getTasks}
        >
          <Text style={styles.buttonText}>All</Text>
        </TouchableOpacity>

        <TouchableOpacity
          style={[
            styles.button,
            selectedStatus === 'done' && styles.activeButton,
          ]}
          onPress={() => getTasksByStatus('done')}
        >
          <Text style={styles.buttonText}>Done</Text>
        </TouchableOpacity>

        <TouchableOpacity
          style={[
            styles.button,
            selectedStatus === 'not_done' && styles.activeButton,
          ]}
          onPress={() => getTasksByStatus('not_done')}
        >
          <Text style={styles.buttonText}>Not Done</Text>
        </TouchableOpacity>

      </View>

      {/* Display Tasks */}
      <FlatList
        data={tasks}
        keyExtractor={(item) => String(item.id)}
        ListEmptyComponent={
          <Text style={styles.emptyText}>No tasks found</Text>
        }
        renderItem={({ item }) => (
          <View style={styles.taskStyle}>
            <Text style={styles.taskTitle}>{item.title}</Text>
            <Text style={styles.status}>{item.status}</Text>
          </View>
        )}
      />

    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 25,
    backgroundColor: '#E3F2FD',
  },

header: {
  flexDirection: 'row',
  justifyContent: 'space-between',
  alignItems: 'center',
  backgroundColor: '#90CAF9',
  paddingHorizontal: 25,
  paddingVertical: 15,
  marginHorizontal: -25,
  marginTop: -25,
  marginBottom: 30,
},

  headerTitle: {
    fontSize: 23,
    fontWeight: 'bold',
    color: '#1565C0',
    marginLeft:5,
  },

  imageButton: {
    width: 45,
    height: 45,
    borderRadius: 30,
    backgroundColor: '#90CAF9',
    justifyContent: 'center',
    alignItems: 'center',
    overflow: 'hidden',
    borderWidth: 2,
    borderColor: '#2196F3',
  },

  profileImage: {
    width: '100%',
    height: '100%',
    backgroundColor: '#e9f0f5',
  },

  title: {
    fontSize: 25,
    fontWeight: 'bold',
    textAlign: 'center',
    color: '#1565C0',
    marginBottom: 25,
  },

  buttonsContainer: {
    flexDirection: 'row',
    gap: 8,
    marginBottom: 25,
  },

  button: {
    flex: 1,
    paddingVertical: 13,
    backgroundColor: '#90CAF9',
    borderRadius: 10,
    alignItems: 'center',
  },

  activeButton: {
    backgroundColor: '#1565C0',
  },

  buttonText: {
    color: '#FFFFFF',
    fontWeight: 'bold',
    fontSize: 14,
  },

  taskStyle: {
    backgroundColor: '#FFFFFF',
    padding: 18,
    borderRadius: 12,
    marginBottom: 12,
    borderLeftWidth: 5,
    borderLeftColor: '#2196F3',
  },

  taskTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#1565C0',
  },

  status: {
    fontSize: 14,
    color: '#4CAF50',
    marginTop: 5,
  },

  emptyText: {
    textAlign: 'center',
    color: '#666666',
    marginTop: 20,
  },
});
