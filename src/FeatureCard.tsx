import { LucideProps } from 'lucide-react';
import { FC, ElementType, useRef, useEffect, useState } from 'react';

interface FeatureCardProps {
  icon: ElementType<LucideProps>;
  title: string;
  description: string;
  animationDelay: string;
  borderColor: string;
  iconColor: string;
  bgColor: string;
}

export const FeatureCard: FC<FeatureCardProps> = ({ icon: Icon, title, description, animationDelay, borderColor, iconColor, bgColor }) => {
  const cardRef = useRef<HTMLDivElement>(null);
  const [isVisible, setIsVisible] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            setIsVisible(true);
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1 }
    );

    const currentCardRef = cardRef.current;
    if (currentCardRef) {
      observer.observe(currentCardRef);
    }

    return () => {
      if (currentCardRef) {
        observer.unobserve(currentCardRef);
      }
    };
  }, []);

  return (
    <div ref={cardRef} className={`flashcard ${isVisible ? 'animate-fade-in-up' : 'opacity-0'} bg-slate-900/50 border-2 ${borderColor} rounded-2xl p-8 hover:shadow-xl transition-all hover:-translate-y-2 backdrop-blur-sm`} style={{ animationDelay: animationDelay }}>
      <div className={`flex items-center justify-center w-16 h-16 ${bgColor} rounded-xl mb-6`}>
        <Icon className={iconColor} size={32} />
      </div>
      <h3 className="text-2xl font-bold mb-3 text-cyan-400">{title}</h3>
      <p className="text-slate-400">{description}</p>
    </div>
  );
};