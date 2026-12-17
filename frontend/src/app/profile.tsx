import React from 'react'
import { Image, StyleSheet, Text, View } from 'react-native'

export default function profile() {
  return (
    <View>
        <Text style={styles.headerTitle}> My Profile</Text>
      <Image
  source={require('../../assets/images/account.png')}
  style={{alignSelf:"center", width: 45, height: 45,borderRadius:"50%", borderColor:"red",marginTop:20 }}
  resizeMode="contain"
/>
    </View>
  )
}
const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 25,
    backgroundColor: '#a3ceef',
  },
    headerTitle: {
    fontSize: 23,
    fontWeight: 'bold',
    color: '#1565C0',
   alignSelf:"center" ,
   marginTop:20, 
  },

});