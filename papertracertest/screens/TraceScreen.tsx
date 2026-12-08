import { useState, useCallback, useEffect, useRef } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TouchableOpacity,
  Dimensions,
  Platform,
  BackHandler,
} from 'react-native';
import * as Brightness from 'expo-brightness';
import * as KeepAwake from 'expo-keep-awake';
import { ArrowLeft, Shield, Sun, Plus, Minus, RotateCw, RotateCcw, Maximize } from 'lucide-react-native';

import TraceCanvas from '../components/TraceCanvas';

const { width: SCREEN_WIDTH, height: SCREEN_HEIGHT } = Dimensions.get('window');

type Props = {
  imageUri: string;
  onBack: () => void;
};

export default function TraceScreen({ imageUri, onBack }: Props) {
  const [locked, setLocked] = useState(false);
  const [brightness, setBrightness] = useState(70); // 0..100, higher = brighter
  const [contrastOutline, setContrastOutline] = useState(false);
  const [toolbarVisible, setToolbarVisible] = useState(true);
  const [recenterKey, setRecenterKey] = useState(0);
  const originalBrightness = useRef<number | null>(null);

  // Lock: freeze image, max brightness, keep screen awake, hide toolbar
  // Unlock: restore brightness, release wake lock, show toolbar
  useEffect(() => {
    if (locked) {
      // Save current brightness and set to max
      Brightness.getBrightnessAsync().then((b) => {
        originalBrightness.current = b;
        Brightness.setBrightnessAsync(1);
      });
      KeepAwake.activateAsync();
      setToolbarVisible(false);
    } else {
      // Restore original brightness
      if (originalBrightness.current != null) {
        Brightness.setBrightnessAsync(originalBrightness.current);
        originalBrightness.current = null;
      }
      KeepAwake.deactivateAsync();
      setToolbarVisible(true);
    }
  }, [locked]);

  // Restore brightness on unmount
  useEffect(() => {
    return () => {
      if (originalBrightness.current != null) {
        Brightness.setBrightnessAsync(originalBrightness.current);
      }
      KeepAwake.deactivateAsync();
    };
  }, []);

  const handleLock = useCallback(() => {
    setLocked((l) => !l);
  }, []);

  const handleRecenter = useCallback(() => {
    setRecenterKey((k) => k + 1);
  }, []);

  const handleBack = useCallback((): boolean => {
    if (locked) {
      // If locked, back button unlocks first instead of exiting
      setLocked(false);
      return true;
    }
    return false;
  }, []);

  useEffect(() => {
    BackHandler.addEventListener('hardwareBackPress', handleBack);
    return () => BackHandler.removeEventListener('hardwareBackPress', handleBack);
  }, [handleBack]);

  return (
    <View style={styles.container}>
      {/* Top bar — hidden when locked */}
      {!locked && toolbarVisible && (
        <View style={styles.topBar}>
          <TouchableOpacity style={styles.iconButton} onPress={onBack}>
            <ArrowLeft size={22} color="#ffffff" strokeWidth={2.4} />
          </TouchableOpacity>
          <Text style={styles.title}>Trace</Text>
          <TouchableOpacity style={styles.iconButton} onPress={handleLock}>
            <Shield size={22} color="#22c55e" strokeWidth={2.4} />
          </TouchableOpacity>
          <Text style={styles.lockText}>LOCKED</Text>
        </View>
      )}

      <TraceCanvas
        imageUri={imageUri}
        locked={locked}
        brightness={brightness}
        contrastOutline={contrastOutline}
        onReset={() => {
          setBrightness(70);
          setContrastOutline(false);
        }}
        recenterKey={recenterKey}
      />

      {/* Bottom controls — hidden when locked */}
      {!locked && toolbarVisible && (
        <View style={styles.bottomControls}>
          <View style={styles.sliderCard}>
            <Sun size={18} color="#fbbf24" strokeWidth={2} />
            <Text style={styles.sliderLabel}>Brightness {brightness}</Text>
            <View style={styles.brightnessRow}>
              <TouchableOpacity
                style={styles.btn}
                onPress={() => setBrightness((b) => Math.max(0, b - 10))}
              >
                <Minus size={18} color="#ffffff" strokeWidth={2.4} />
              </TouchableOpacity>
              <TouchableOpacity
                style={styles.btn}
                onPress={() => setBrightness((b) => Math.min(100, b + 10))}
              >
                <Plus size={18} color="#ffffff" strokeWidth={2.4} />
              </TouchableOpacity>
            </View>
            <Monitor size={18} color="#64748b" strokeWidth={2} />
            <Text style={styles.hint}>dim screen to trace through paper</Text>
          </View>

          <TouchableOpacity
            style={[
              styles.toggleCard,
              contrastOutline && styles.toggleCardActive,
            ]}
            onPress={() => setContrastOutline((c) => !c)}
          >
            <Monitor size={18} color={contrastOutline ? '#22c55e' : '#94a3b8'} strokeWidth={2} />
            <Text style={[
              styles.toggleLabel,
              contrastOutline && styles.toggleLabelActive,
            ]}>
              Contrast outline
            </Text>
          </TouchableOpacity>

          <TouchableOpacity style={styles.recenterBtn} onPress={handleRecenter}>
            <Maximize size={18} color="#ffffff" strokeWidth={2.4} />
          </TouchableOpacity>
        </View>
      )}

      {/* Lock indicator — always visible, even when toolbar hidden */}
      <View style={[styles.lockIndicator, locked && styles.lockIndicatorActive]}>
        <Shield size={16} color={locked ? '#22c55e' : '#64748b'} strokeWidth={2} />
        <Text style={[styles.lockIndicatorText, locked && styles.lockIndicatorTextActive]}>
          {locked ? 'LOCKED' : 'UNLOCKED'}
        </Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#0b0f19',
  },
  topBar: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    paddingTop: Platform.OS === 'android' ? 26 : 10,
    paddingHorizontal: 16,
    paddingBottom: 8,
  },
  iconButton: {
    width: 44,
    height: 44,
    alignItems: 'center',
    justifyContent: 'center',
    hitSlop: { top: 8, bottom: 8, left: 8, right: 8 },
  },
  title: {
    fontSize: 18,
    fontWeight: '700',
    color: '#ffffff',
  },
  lockText: {
    fontSize: 12,
    fontWeight: '600',
    color: '#64748b',
  },
  bottomControls: {
    gap: 12,
    paddingHorizontal: 16,
    paddingBottom: Platform.OS === 'android' ? 24 : 20,
  },
  sliderCard: {
    backgroundColor: '#111827',
    borderWidth: 1,
    borderColor: '#334155',
    borderRadius: 14,
    paddingHorizontal: 14,
    paddingVertical: 14,
    flexDirection: 'row',
    alignItems: 'center',
    gap: 12,
  },
  sliderLabel: {
    color: '#f1f5f9',
    fontSize: 15,
    fontWeight: '600',
    minWidth: 70,
  },
  brightnessRow: {
    flexDirection: 'row',
    gap: 8,
  },
  btn: {
    width: 32,
    height: 32,
    borderRadius: 16,
    backgroundColor: '#334155',
    alignItems: 'center',
    justifyContent: 'center',
  },
  hint: {
    color: '#64748b',
    fontSize: 12,
    marginTop: 4,
  },
  toggleCard: {
    backgroundColor: '#111827',
    borderWidth: 1,
    borderColor: '#334155',
    borderRadius: 12,
    flexDirection: 'row',
    alignItems: 'center',
    gap: 10,
    paddingHorizontal: 14,
    paddingVertical: 10,
    alignSelf: 'flex-start',
  },
  toggleCardActive: {
    borderColor: '#22c55e',
    backgroundColor: 'rgba(34, 197, 94, 0.1)',
  },
  toggleLabel: {
    color: '#cbd5e1',
    fontSize: 14,
    fontWeight: '600',
  },
  toggleLabelActive: {
    color: '#22c55e',
  },
  recenterBtn: {
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: 'rgba(0, 0, 0, 0.55)',
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
    borderColor: 'rgba(255, 255, 255, 0.35)',
    marginLeft: 8,
  },
  lockIndicator: {
    position: 'absolute',
    top: Platform.OS === 'android' ? 26 : 10,
    right: 16,
    flexDirection: 'row',
    alignItems: 'center',
    gap: 6,
    backgroundColor: 'rgba(0, 0, 0, 0.5)',
    borderRadius: 20,
    paddingHorizontal: 10,
    paddingVertical: 6,
    borderWidth: 1,
    borderColor: 'rgba(255, 255, 255, 0.2)',
  },
  lockIndicatorActive: {
    backgroundColor: 'rgba(34, 197, 94, 0.2)',
    borderColor: 'rgba(34, 197, 94, 0.5)',
  },
  lockIndicatorText: {
    color: '#64748b',
    fontSize: 12,
    fontWeight: '600',
  },
  lockIndicatorTextActive: {
    color: '#22c55e',
  },
});
