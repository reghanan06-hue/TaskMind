
import React, { useState } from 'react';

import {
  View,
  Text,
  TextInput,
  TouchableOpacity,
  StyleSheet,
  Alert,
  ActivityIndicator,
} from 'react-native';

import { router } from 'expo-router';
import { loginUser } from '../../api/auth';

export default function LoginScreen() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    if (!email.trim() || !password) {
      Alert.alert('Error', 'Please enter email and password');
      return;
    }

    try {
      setLoading(true);

      const data = await loginUser(email.trim(), password);

      console.log('LOGIN SUCCESS:', data);

      if (data.message === 'Login successful') {
        Alert.alert('Success', 'Login successful!');
        router.replace('/task');
      }

   
} catch (error: any) {
  console.log('FULL ERROR:', error);
  console.log('ERROR MESSAGE:', error?.message);
  console.log('ERROR CODE:', error?.code);
  console.log('ERROR RESPONSE:', error?.response?.data);
  console.log('ERROR STATUS:', error?.response?.status);
  console.log('ERROR URL:', error?.config?.baseURL, error?.config?.url);

  Alert.alert(
    'Login Failed',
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
      <Text style={styles.title}>Welcome Back!</Text>

      <Text style={styles.subtitle}>
        Login to your TaskMind account
      </Text>

      <TextInput
        style={styles.input}
        placeholder="Enter your email"
        placeholderTextColor="#1f2a32"
        value={email}
        onChangeText={setEmail}
        keyboardType="email-address"
        autoCapitalize="none"
        autoCorrect={false}
      />

      <TextInput
        style={styles.input}
        placeholder="Enter your password"
        placeholderTextColor="#1f2a32"
        value={password}
        onChangeText={setPassword}
        secureTextEntry
      />

      <TouchableOpacity
        style={styles.btnLogin}
        onPress={handleLogin}
        disabled={loading}
      >
        {loading ? (
          <ActivityIndicator color="#FFFFFF" />
        ) : (
          <Text style={styles.btnText}>Login</Text>
        )}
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
    fontSize: 30,
    fontWeight: 'bold',
    color: '#0D47A1',
    marginBottom: 10,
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
    color: '#1a2432',
  },
  btnLogin: {
    height: 55,
    borderRadius: 12,
    backgroundColor: '#2196F3',
    justifyContent: 'center',
    alignItems: 'center',
  },
  btnText: {
    color: '#FFFFFF',
    fontSize: 18,
    fontWeight: 'bold',
  },
});
