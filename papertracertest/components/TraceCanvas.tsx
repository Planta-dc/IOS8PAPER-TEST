import { useState, useCallback } from 'react';
import {
  StyleSheet,
  View,
  Image,
  Dimensions,
  Platform,
  StatusBar,
  TouchableOpacity,
  PanResponder,
} from 'react-native';
import { RefreshCw, RotateCw, RotateCcw, Lock } from 'lucide-react-native';

const { width: SCREEN_WIDTH, height: SCREEN_HEIGHT } = Dimensions.get('window');
const CANVAS_HEIGHT = SCREEN_HEIGHT - (Platform.OS === 'android' ? 24 : 0);

type Props = {
  imageUri: string;
  locked: boolean;
  brightness: number;
  contrastOutline: boolean;
  onReset: () => void;
  recenterKey: number;
};

export default function TraceCanvas({
  imageUri,
  locked,
  brightness,
  contrastOutline,
  onReset,
  recenterKey,
}: Props) {
  const [scale, setScale] = useState(0.75);
  const [tx, setTx] = useState(0);
  const [ty, setTy] = useState(-CANVAS_HEIGHT * 0.08);
  const [rot, setRot] = useState(0);

  // Recenter when the key changes
  useCallback(() => {
    setScale(0.75);
    setTx(0);
    setTy(-CANVAS_HEIGHT * 0.08);
    setRot(0);
  }, [recenterKey]); // eslint-disable-line react-hooks/exhaustive-deps

  const panResponder = useCallback(
    PanResponder.create({
      onStartShouldSetPanResponder: () => !locked,
      onMoveShouldSetPanResponder: () => !locked,
      onPanResponderMove: (_, gestureState) => {
        if (locked) return;
        setTx((t) => t + gestureState.dx);
        setTy((t) => t + gestureState.dy);
      },
    }),
    [locked]
  );

  const dimOpacity = Math.max(0, Math.min(1, (100 - brightness) / 100) * 0.85);

  // Hide controls when locked (Papercopy: toolbar auto-hides when locked)
  const showControls = !locked;

  return (
    <View style={styles.canvas}>
      <StatusBar style="light" />
      <View
        {...panResponder.panHandlers}
        style={[
          styles.canvasInner,
          {
            transform: [
              { translateX: tx },
              { translateY: ty },
              { scale },
              { rotate: `${rot}deg` },
            ],
          },
        ]}
      >
        <Image
          source={{ uri: imageUri }}
          style={[{ width: SCREEN_WIDTH, height: CANVAS_HEIGHT }]}
          resizeMode="contain"
        />
      </View>

      {/* Brightness dim overlay */}
      {dimOpacity > 0.01 && (
        <View style={[styles.dimOverlay, { opacity: dimOpacity }]} />
      )}

      {/* Contrast outline overlay */}
      {contrastOutline && <View style={styles.outlineOverlay} />}

      {/* Controls — hidden when locked */}
      {showControls && (
        <View style={styles.controls}>
          <TouchableOpacity style={styles.controlButton} onPress={onReset}>
            <RefreshCw size={20} color="#ffffff" strokeWidth={2.4} />
          </TouchableOpacity>
          <TouchableOpacity style={styles.controlButton} onPress={() => setRot((r) => r - 15)}>
            <RotateCcw size={20} color="#ffffff" strokeWidth={2.4} />
          </TouchableOpacity>
          <TouchableOpacity style={styles.controlButton} onPress={() => setRot((r) => r + 15)}>
            <RotateCw size={20} color="#ffffff" strokeWidth={2.4} />
          </TouchableOpacity>
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  canvas: {
    flex: 1,
    backgroundColor: '#000000',
  },
  canvasInner: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  dimOverlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: '#000000',
  },
  outlineOverlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: 'rgba(0, 255, 255, 0.15)',
  },
  controls: {
    position: 'absolute',
    bottom: 16,
    right: 16,
    flexDirection: 'row',
    gap: 8,
  },
  controlButton: {
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: 'rgba(0, 0, 0, 0.55)',
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 1,
    borderColor: 'rgba(255, 255, 255, 0.35)',
  },
});
