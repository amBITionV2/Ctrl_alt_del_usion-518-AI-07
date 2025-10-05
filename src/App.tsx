import { ChevronDown } from 'lucide-react';
import { CorePowersSection } from './CorePowersSection';
import backgroundVideo from './background-animation.mp4';


function App() {

  const scrollToNextSection = () => {
    const nextSection = document.getElementById('core-powers');
    nextSection?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <div className="min-h-screen text-white bg-slate-950">
      {/* Fixed Navigation */}
      <nav className="fixed top-0 left-0 right-0 z-50 bg-slate-950/80 backdrop-blur-lg border-b border-cyan-500/20">
        <div className="max-w-7xl mx-auto px-8 py-4 flex items-center justify-between">
          <div className="text-2xl font-bold">
            Zeni<span className="text-cyan-400">us</span>
          </div>
          <div className="flex gap-8 items-center">
            <a href="#home" className="hover:text-cyan-400 transition-colors">Home</a>
            <a href="#core-powers" className="hover:text-cyan-400 transition-colors">Features</a>
            <a href="#get-started" className="hover:text-cyan-400 transition-colors">Get Started</a>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section id="home" className="relative isolate min-h-screen flex flex-col items-center justify-center px-8 pt-20 overflow-hidden">
        <video
          autoPlay
          loop
          muted
          playsInline
          className="absolute top-0 left-0 w-full h-full object-cover -z-20 brightness-50"
        >
          <source src={backgroundVideo} type="video/mp4" />
          Your browser does not support the video tag.
        </video>
        <div className="absolute inset-0 bg-black/70 -z-10"></div>
        <div className="max-w-5xl mx-auto text-center space-y-8">
          <h1 className="text-7xl font-bold bg-gradient-to-r from-cyan-400 via-blue-400 to-purple-500 bg-clip-text text-transparent animate-gradient">
            Zenius
          </h1>
          <h2 className="text-4xl font-semibold text-slate-300">
            AI-powered learning companion for the digital generation
          </h2>
          <p className="text-xl text-slate-400 max-w-3xl mx-auto leading-relaxed">
            Transform boring lectures into engaging, bite-sized content with AI-powered transcription,
            Gen Z-friendly summaries, and smart, interactive flashcards.
          </p>
          <a href="http://localhost:8501/" target="_blank" className="px-12 py-4 text-lg font-semibold bg-gradient-to-r from-cyan-500 to-blue-600 rounded-xl hover:shadow-2xl hover:shadow-cyan-500/50 transition-all transform hover:scale-105 neon-glow">
            Start Learning
          </a>
        </div>

        {/* Scroll Indicator */}
        <button
          onClick={scrollToNextSection}
          className="absolute bottom-12 flex flex-col items-center gap-2 text-cyan-400 hover:text-cyan-300 transition-colors cursor-pointer animate-bounce"
        >
          <span className="text-sm uppercase tracking-widest">Scroll</span>
          <ChevronDown size={32} />
        </button>
      </section>

      <CorePowersSection />

      {/* Concept Demonstration Section */}
      <section className="py-24 px-8 bg-gradient-to-b from-slate-950 via-slate-900 to-black">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-5xl font-bold text-center mb-16">
            How We Make Complex Concepts Simple
          </h2>

          <div className="grid grid-cols-2 gap-12">
            {/* Traditional Learning */}
            <div className="bg-slate-900/50 border-2 border-slate-700 rounded-2xl p-10 space-y-6">
              <h3 className="text-3xl font-bold text-slate-300">Textbook Explanation</h3>

              {/* Chemical Structure Images */}
              <div className="space-y-4">
                <div className="bg-slate-800/50 rounded-xl p-4 border-2 border-cyan-500/30 neon-glow-subtle">
                  <img
                    src="/unnamed.png"
                    alt="Imidazole structure with H+ equivalence"
                    className="w-full h-auto rounded-lg"
                  />
                </div>
                <div className="bg-slate-800/50 rounded-xl p-4 border-2 border-cyan-500/30 neon-glow-subtle">
                  <img
                    src="/Screenshot 2025-10-04 112950.png"
                    alt="Imidazole protonation reaction"
                    className="w-full h-auto rounded-lg"
                  />
                </div>
              </div>

              <p className="text-slate-300 leading-relaxed text-sm">
                The proton (H+) will be added to the top (imine-type) nitrogen because its lone pair
                is more available and its protonation does not disrupt the aromaticity of the ring.
                The product of this reaction is the imidazolium cation, which is stable and remains aromatic.
                The positive charge is delocalized across both nitrogen atoms through resonance.
              </p>
            </div>

            {/* Lecture Whisperer Style */}
            <div className="bg-gradient-to-br from-slate-900 via-blue-900/30 to-purple-900/30 border-2 border-cyan-400 rounded-2xl p-10 space-y-6 neon-glow">
              <h3 className="text-3xl font-bold text-cyan-400">Zenius Style</h3>

              {/* Meme GIFs */}
              <div className="space-y-6">
                {/* Meme 1 */}
                <div className="bg-slate-800/50 rounded-xl p-6 border-2 border-purple-500/50">
                  <div className="flex justify-center mb-4">
                    <img
                      src="/video 1 gif.gif"
                      alt="Bollywood meme - PROTON ko BASE pasand hai"
                      className="rounded-lg max-h-96 w-auto"
                    />
                  </div>
                  <p className="text-cyan-300 text-base font-semibold text-center">
                    H+ always prefers the base (nitrogen with localized lone pair)
                  </p>
                </div>

                {/* Meme 2 */}
                <div className="bg-slate-800/50 rounded-xl p-6 border-2 border-purple-500/50">
                  <div className="flex justify-center mb-4">
                    <img
                      src="/Untitled video - Made with Clipchamp (3).gif"
                      alt="Localized lone pair chase meme"
                      className="rounded-lg max-h-96 w-auto"
                    />
                  </div>
                  <p className="text-cyan-300 text-base font-semibold text-center">
                    When your lone pair isn't tied up in aromaticity, H+ comes straight for you!
                  </p>
                </div>
              </div>

              <p className="text-slate-200 leading-relaxed font-medium">
                Interactive memes and visual explanations make complex chemistry concepts
                instantly memorable and fun to learn!
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Call-to-Action Section */}
      <section id="get-started" className="py-32 px-8 bg-black">
        <div className="max-w-4xl mx-auto text-center space-y-8">
          <h2 className="text-6xl font-bold">Ready to Transform Your Learning?</h2>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-slate-800 py-8 px-8">
        <div className="max-w-7xl mx-auto text-center">
          <div className="text-xl font-bold mb-2">
            Zeni<span className="text-cyan-400">us</span>
          </div>
          <p className="text-slate-500 text-sm">
            © 2025 Zenius — AI-powered study buddy for the next generation
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;