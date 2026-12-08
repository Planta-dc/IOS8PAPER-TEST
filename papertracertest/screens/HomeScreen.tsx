import { useState } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TouchableOpacity,
  ScrollView,
  Image,
  Dimensions,
  Platform,
} from 'react-native';
import { Sparkles, Lock, Image as Picture, Camera } from 'lucide-react-native';

const { width } = Dimensions.get('window');

const EXPLORE_ITEMS = [
  { id: '1', label: 'Cat', color: '#ffedd5' },
  { id: '2', label: 'Rose', color: '#ffe5e5' },
  { id: '3', label: 'Butterfly', color: '#e0f7fa' },
  { id: '4', label: 'Lettering', color: '#f3e8ff' },
  { id: '5', label: 'Hand', color: '#ffefd9' },
  { id: '6', label: 'Leaf', color: '#e8f5e9' },
];

const cardSize = (width - 48) / 2;

type Props = {
  onPickFromGallery: () => void;
  onOpenCamera: () => void;
};

export default function HomeScreen({ onPickFromGallery, onOpenCamera }: Props) {
  const [selectedExplore, setSelectedExplore] = useState<string | null>(null);

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <View style={styles.headerContent}>
          <Text style={styles.title}>Paper Tracer</Text>
          <Text style={styles.subtitle}>Trace any image onto paper</Text>
        </View>
      </View>

      <ScrollView contentContainerStyle={styles.scrollContent} showsVerticalScrollIndicator={false}>
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Start from</Text>
          <View style={styles.actionRow}>
            <TouchableOpacity style={styles.actionButton} onPress={onPickFromGallery}>
              <Picture size={24} color="#6366f1" strokeWidth={2} />
              <Text style={styles.actionLabel}>Gallery</Text>
            </TouchableOpacity>
            <TouchableOpacity style={styles.actionButton} onPress={onOpenCamera}>
              <Camera size={24} color="#6366f1" strokeWidth={2} />
              <Text style={styles.actionLabel}>Camera</Text>
            </TouchableOpacity>
          </View>
        </View>

        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Explore library</Text>
          <View style={styles.exploreGrid}>
            {EXPLORE_ITEMS.map((item) => (
              <TouchableOpacity
                key={item.id}
                style={[
                  styles.exploreCard,
                  selectedExplore === item.id && styles.exploreCardActive,
                ]}
                onPress={() => setSelectedExplore(selectedExplore === item.id ? null : item.id)}
              >
                <View style={styles.exploreCardInner}>
                  <View style={[styles.explorePlaceholder, { backgroundColor: item.color }]} />
                  <Text style={styles.exploreLabel}>{item.label}</Text>
                </View>
                {selectedExplore === item.id && (
                  <View style={styles.checkBadge}>
                    <Text style={styles.checkText}>✓</Text>
                  </View>
                )}
              </TouchableOpacity>
            ))}
          </View>
          {selectedExplore && (
            <View style={styles.exploreSelectedBar}>
              <Sparkles size={16} color="#22c55e" strokeWidth={2} />
              <Text style={styles.exploreSelectedText}>
                {selectedExplore} selected &mdash; open in tracer (demo)
              </Text>
            </View>
          )}
        </View>

        <View style={styles.tipCard}>
          <Lock size={20} color="#64748b" strokeWidth={2} />
          <Text style={styles.tipText}>
            Lock the canvas while tracing so the image won't shift under your paper.
          </Text>
        </View>
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#0b0f19',
  },
  header: {
    paddingTop: Platform.OS === 'android' ? 24 : 16,
    paddingHorizontal: 20,
    paddingBottom: 12,
  },
  headerContent: {
    alignItems: 'center',
  },
  title: {
    fontSize: 34,
    fontWeight: '800',
    color: '#ffffff',
    letterSpacing: -0.5,
  },
  subtitle: {
    fontSize: 15,
    color: '#94a3b8',
    marginTop: 4,
  },
  scrollContent: {
    paddingHorizontal: 20,
    paddingBottom: 30,
    alignItems: 'center',
  },
  section: {
    width: '100%',
    marginBottom: 24,
    alignItems: 'center',
  },
  sectionTitle: {
    fontSize: 17,
    fontWeight: '700',
    color: '#e2e8f0',
    marginBottom: 14,
    alignSelf: 'flex-start',
  },
  actionRow: {
    flexDirection: 'row',
    gap: 12,
  },
  actionButton: {
    flex: 1,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    gap: 10,
    backgroundColor: '#111827',
    borderWidth: 1.5,
    borderColor: '#334155',
    borderRadius: 14,
    paddingVertical: 16,
    minHeight: 56,
  },
  actionLabel: {
    color: '#f1f5f9',
    fontSize: 16,
    fontWeight: '600',
  },
  exploreGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 12,
    justifyContent: 'center',
  },
  exploreCard: {
    width: cardSize,
    height: cardSize * 0.85,
    backgroundColor: '#111827',
    borderWidth: 1.5,
    borderColor: '#334155',
    borderRadius: 16,
    overflow: 'hidden',
    alignItems: 'center',
    justifyContent: 'center',
    position: 'relative',
  },
  exploreCardActive: {
    borderColor: '#22c55e',
  },
  exploreCardInner: {
    alignItems: 'center',
    justifyContent: 'center',
  },
  explorePlaceholder: {
    width: 70,
    height: 70,
    borderRadius: 18,
    marginBottom: 10,
  },
  exploreLabel: {
    color: '#cbd5e1',
    fontSize: 15,
    fontWeight: '600',
  },
  checkBadge: {
    position: 'absolute',
    top: 8,
    right: 8,
    width: 26,
    height: 26,
    backgroundColor: '#22c55e',
    borderRadius: 13,
    alignItems: 'center',
    justifyContent: 'center',
    borderWidth: 2,
    borderColor: '#0b0f19',
  },
  checkText: {
    color: '#ffffff',
    fontSize: 14,
    fontWeight: '700',
    lineHeight: 20,
  },
  exploreSelectedBar: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
    backgroundColor: '#14532d',
    borderRadius: 10,
    paddingHorizontal: 12,
    paddingVertical: 8,
    marginTop: 14,
  },
  exploreSelectedText: {
    color: '#bbf7d0',
    fontSize: 14,
    fontWeight: '600',
  },
  tipCard: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 10,
    backgroundColor: '#111827',
    borderWidth: 1,
    borderColor: '#334155',
    borderRadius: 14,
    paddingHorizontal: 16,
    paddingVertical: 14,
    width: '100%',
  },
  tipText: {
    color: '#94a3b8',
    fontSize: 14,
    lineHeight: 20,
  },
});
