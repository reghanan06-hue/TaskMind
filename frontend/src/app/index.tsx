
import { View, Text, StyleSheet, TouchableOpacity,Image  } from 'react-native';
import { router } from 'expo-router';

export default function HomeScreen() {
  return (
    <View style={styles.container}>

<Image
  source={require('../../assets/images/TaskMind.png')}
  style={{ width: 200, height: 200 }}
  resizeMode="contain"
/>
      {/* <Text style={styles.logo}>TaskMind</Text> */}

      <Text style={styles.title}>
        Welcome to TaskMind
      </Text>

      <Text style={styles.subtitle}>
        Discover a simple and modern mobile experience.
      </Text>

      <TouchableOpacity
        style={styles.loginButton}
        onPress={() => router.push('/login')}
      >
        <Text style={styles.loginText}>Login</Text>
      </TouchableOpacity>

      <TouchableOpacity
        style={styles.registerButton}
        onPress={() => router.push('/register')}
      >
        <Text style={styles.registerText}>Create Account</Text>
      </TouchableOpacity>

    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#E3F2FD',
    justifyContent: 'center',
    alignItems: 'center',
    padding: 25,
  },
  logo: {
    fontSize: 30,
    fontWeight: 'bold',
    color: '#279ad3',
    marginBottom: 50,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#0F172A',
    marginBottom: 12,
    textAlign: 'center',
  },
  subtitle: {
    fontSize: 15,
    color: '#64748B',
    textAlign: 'center',
    marginBottom: 40,
  },
  loginButton: {
    backgroundColor: '#2196F3',
    width: '100%',
    padding: 16,
    borderRadius: 12,
    alignItems: 'center',
    marginBottom: 15,
  },
  loginText: {
    color: '#FFFFFF',
    fontSize: 16,
    fontWeight: 'bold',
  },
  registerButton: {
    borderWidth: 1,
    borderColor: '#2196F3',
    width: '100%',
    padding: 16,
    borderRadius: 12,
    alignItems: 'center',
  },
  registerText: {
    color: '#2563EB',
    fontSize: 16,
    fontWeight: 'bold',
  },
});
