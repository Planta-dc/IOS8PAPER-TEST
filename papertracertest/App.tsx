import { StatusBar } from 'expo-status-bar';
import { useState, useCallback } from 'react';
import { StyleSheet, Text, View, Platform } from 'react-native';
import * as ImagePicker from 'expo-image-picker';

import HomeScreen from './screens/HomeScreen';
import TraceScreen from './screens/TraceScreen';

export type AppScreen = 'home' | 'trace';

export default function App() {
  const [screen, setScreen] = useState<AppScreen>('home');
  const [imageUri, setImageUri] = useState<string | null>(null);

  const pickFromGallery = useCallback(async () => {
    const result = await ImagePicker.launchImageLibraryAsync({
      mediaTypes: ImagePicker.MediaTypeOptions.Images,
      allowsSelection: true,
      aspect: [4, 3],
    });
    if (!result.canceled && result.assets[0]) {
      setImageUri(result.assets[0].uri);
      setScreen('trace');
    }
  }, []);

  const openCamera = useCallback(async () => {
    const result = await ImagePicker.launchCameraAsync({
      mediaTypes: ImagePicker.MediaTypeOptions.Images,
      allowsSelection: true,
      aspect: [4, 3],
    });
    if (!result.canceled && result.assets[0]) {
      setImageUri(result.assets[0].uri);
      setScreen('trace');
    }
  }, []);

  return (
    <View style={styles.container}>
      <StatusBar style="auto" />
      {screen === 'home' ? (
        <HomeScreen
          onPickFromGallery={pickFromGallery}
          onOpenCamera={openCamera}
        />
      ) : (
        <TraceScreen
          imageUri={imageUri!}
          onBack={() => setScreen('home')}
        />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#0b0f19',
  },
});
