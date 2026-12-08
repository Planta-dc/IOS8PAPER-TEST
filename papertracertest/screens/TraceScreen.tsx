import { useState, useCallback } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TouchableOpacity,
  Dimensions,
  Platform,
} from 'react-native';
import { ArrowLeft, Shield, Sun, Plus, Minus, Monitor } from 'lucide-react-native';

import TraceCanvas from '../components/TraceCanvas';

const { width: SCREEN_WIDTH } = Dimensions.get('window');

type Props = {
  imageUri: string;
  onBack: () => void;
};

export default function TraceScreen({ imageUri, onBack }: Props) {
  const [locked, setLocked] = useState(false);
  const [brightness, setBrightness] = useState(70); // 0..100, higher = brighter
  const [contrastOutline, setContrastOutline] = useState(false);

  const handleLock = useCallback(() => setLocked((l) => !l), []);

  return (
    <View style={styles.container}>
      {/* Top bar */}
      <View style={styles.topBar}>
        <TouchableOpacity style={styles.iconButton} onPress={onBack}>
          <ArrowLeft size={22} color="#ffffff" strokeWidth={2.4} />
        </TouchableOpacity>
        <Text style={styles.title}>Trace</Text>
        <TouchableOpacity style={styles.iconButton} onPress={handleLock}>
          <Shield size={22} color={locked ? '#22c55e' : '#94a3b8'} strokeWidth={2.4} />
        </TouchableOpacity>
        <Text style={styles.lockText}>{locked ? 'LOCKED' : 'UNLOCKED'}</Text>
      </View>

      <TraceCanvas
        imageUri={imageUri}
        locked={locked}
        brightness={brightness}
        contrastOutline={contrastOutline}
        onReset={() => {
          setBrightness(70);
          setContrastOutline(false);
        }}
      />

      {/* Bottom controls */}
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
});
