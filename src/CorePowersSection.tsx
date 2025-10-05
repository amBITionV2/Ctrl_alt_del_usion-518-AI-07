import { Zap, FileText, Brain, Target, Gamepad2, RefreshCw } from 'lucide-react';
import { FeatureCard } from './FeatureCard';

const features = [
  {
    icon: Zap,
    title: "Real-time AI Lecture Transcription",
    description: "Never miss a word",
    borderColor: "border-cyan-500",
    iconColor: "text-cyan-400",
    bgColor: "bg-cyan-500/20",
  },
  {
    icon: FileText,
    title: "Gen Z-friendly, meme-rich Summaries",
    description: "Learning that actually speaks your language",
    borderColor: "border-teal-500",
    iconColor: "text-teal-400",
    bgColor: "bg-teal-500/20",
  },
  {
    icon: Brain,
    title: "Smart Flashcards for easy revision",
    description: "AI-powered study cards that adapt",
    borderColor: "border-purple-500",
    iconColor: "text-purple-400",
    bgColor: "bg-purple-500/20",
  },
  {
    icon: Target,
    title: "Never miss key info again",
    description: "Intelligent highlight detection",
    borderColor: "border-cyan-500",
    iconColor: "text-cyan-400",
    bgColor: "bg-cyan-500/20",
  },
  {
    icon: Gamepad2,
    title: "Learning made engaging and fun",
    description: "Gamified education experience",
    borderColor: "border-teal-500",
    iconColor: "text-teal-400",
    bgColor: "bg-teal-500/20",
  },
  {
    icon: RefreshCw,
    title: "Turn boring notes into interactive study cards",
    description: "Transform passive content into active learning",
    borderColor: "border-purple-500",
    iconColor: "text-purple-400",
    bgColor: "bg-purple-500/20",
  },
];

export const CorePowersSection = () => {

  return (
    <section id="core-powers" className="py-24 px-8 bg-gradient-to-b from-black to-slate-950">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="text-5xl font-bold mb-4">Core Powers</h2>
          <p className="text-xl text-slate-400">The essential capabilities that transform your learning experience</p>
        </div>
        <div className="grid grid-cols-3 gap-6">
          {features.map((feature, index) => (
            <FeatureCard key={feature.title} {...feature} animationDelay={`${index * 0.1}s`} />
          ))}
        </div>
      </div>
    </section>
  );
};