
import { useRouter } from 'expo-router';
import React, { useState } from 'react';
import {
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View,
  Alert,
  ActivityIndicator,
} from 'react-native';

import { registerUser } from '../../api/auth';

export default function Registrer() {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassWord] = useState('');
  const [age, setAge] = useState('');
  const [loading, setLoading] = useState(false);

  const router = useRouter();

  const handleRegister = async () => {
    if (!name.trim() || !email.trim() || !password || !age) {
      Alert.alert('Error', 'Please fill in all fields');
      return;
    }

    if (!/^\S+@\S+\.\S+$/.test(email.trim())) {
      Alert.alert('Error', 'Enter a valid email');
      return;
    }

    if (!Number.isInteger(Number(age)) || Number(age) <= 0) {
      Alert.alert('Error', 'Enter a valid age');
      return;
    }

    try {
      setLoading(true);

      const data = await registerUser(
        name,
        email,
        password,
        Number(age)
      );

      console.log('REGISTER SUCCESS:', data);

      Alert.alert('Success', 'Account created successfully!');

      router.replace('/login');

    } catch (error: any) {
      console.log('REGISTER ERROR:', error?.message);
      console.log('REGISTER DATA:', error?.response?.data);

      Alert.alert(
        'Registration Failed',
        error?.response?.data?.detail ||
        error?.message ||
        'Something went wrong'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.subtitle}>
        Create your account
      </Text>

      <TextInput
        style={styles.input}
        placeholder="Enter your name"
        placeholderTextColor="#90CAF9"
        value={name}
        onChangeText={setName}
      />

      <TextInput
        style={styles.input}
        placeholder="Enter your email"
        placeholderTextColor="#90CAF9"
        value={email}
        onChangeText={setEmail}
        keyboardType="email-address"
        autoCapitalize="none"
      />

      <TextInput
        style={styles.input}
        placeholder="Enter your password"
        placeholderTextColor="#90CAF9"
        secureTextEntry
        value={password}
        onChangeText={setPassWord}
      />

      <TextInput
        style={styles.input}
        placeholder="Enter your age"
        placeholderTextColor="#90CAF9"
        keyboardType="numeric"
        value={age}
        onChangeText={setAge}
      />

      <TouchableOpacity
        onPress={handleRegister}
        style={styles.btnRegister}
        disabled={loading}
      >
        {loading ? (
          <ActivityIndicator color="#FFFFFF" />
        ) : (
          <Text style={styles.btnText}>
            Create account
          </Text>
        )}
      </TouchableOpacity>

      <TouchableOpacity
        onPress={() => router.navigate('/login')}
        style={styles.btnRoutern}
      >
        <Text style={styles.retournText}>
          Return
        </Text>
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
  subtitle: {
    fontSize: 16,
    color: '#2196F3',
    marginBottom: 30,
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
    marginBottom: 15,
  },
  btnText: {
    color: '#FFFFFF',
    fontSize: 18,
    fontWeight: 'bold',
  },
  btnRoutern: {
    borderWidth: 1,
    borderColor: '#94caf7',
    width: '100%',
    padding: 16,
    borderRadius: 12,
    alignItems: 'center',
  },
  retournText: {
    color: '#2563EB',
    fontSize: 16,
    fontWeight: 'bold',
  },
});
