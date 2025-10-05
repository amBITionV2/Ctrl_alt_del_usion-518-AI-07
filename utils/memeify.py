import random
import re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
import requests
from io import BytesIO
import google.generativeai as genai
import json
from datetime import datetime

# Configure the Gemini API key
genai.configure(api_key="AIzaSyD2TCzu67Qsr7M8nuk0IhIocKSrWlziPdY")

MEME_TEMPLATES = {
    "m1": "assets/meme_templates/m10.jpeg", # Placeholder for m1.png
    "m2": "assets/meme_templates/m2.webp", 
    "m3": "assets/meme_templates/m3.webp",
    "m4": "assets/meme_templates/m11.jpeg", # Placeholder for m4.png
    "m5": "assets/meme_templates/m5.jpeg",
    "m6": "assets/meme_templates/m6.webp",
    "m7": "assets/meme_templates/m7.jpeg",
    "m8": "assets/meme_templates/m8.jpeg",
    "m9": "assets/meme_templates/m9.jpeg",
    "m10": "assets/meme_templates/m10.jpeg",
    "m11": "assets/meme_templates/m11.jpeg",
    "m12": "assets/meme_templates/m2.webp", # Placeholder for m12.png
    "m13": "assets/meme_templates/m3.webp"  # Placeholder for m13.png
}

# Global template tracking for diversity
_used_templates = set()
_chunk_counter = 0

def list_available_models():
    """List available Gemini models"""
    try:
        for model in genai.list_models():
            print(f"Model: {model.name}")
    except Exception as e:
        print(f"Error listing models: {e}")

def extract_learning_concepts(transcript):
    """Extract educational concepts, formulas, and key learning points from transcript"""
    if not transcript:
        return {
            "concept": "learning concepts",
            "explanation": "understanding key ideas",
            "importance": "building knowledge",
            "key_insight": "everything connects",
            "formula": "knowledge = understanding × practice",
            "formula_name": "Learning Formula",
            "what_it_does": "helps build understanding",
            "memory_trick": "practice makes perfect",
            "simple_explanation": "breaking down complex ideas",
            "analogy": "connecting the dots",
            "simple_purpose": "makes learning easier"
        }
    
    # Enhanced pattern-based extraction (reliable without API)
    text = transcript.lower()
    concepts = {}
    
    # Mathematics patterns
    if any(word in text for word in ['derivative', 'differential', 'rate of change']):
        concepts.update({
            'concept': 'derivatives',
            'explanation': 'measure how fast functions change',
            'key_insight': 'derivatives are slopes of curves',
            'formula': 'd/dx(x²) = 2x',
            'formula_name': 'derivative rule',
            'what_it_does': 'finds the slope at any point',
            'memory_trick': 'power rule: bring down exponent, reduce power by 1',
            'simple_explanation': 'finding steepness of curves',
            'analogy': 'like speedometer for math functions',
            'simple_purpose': 'measures instantaneous change'
        })
    elif any(word in text for word in ['integral', 'integration', 'area under']):
        concepts.update({
            'concept': 'integrals',
            'explanation': 'find area under curves',
            'key_insight': 'integrals are opposite of derivatives',
            'formula': '∫x dx = x²/2 + C',
            'formula_name': 'integration rule',
            'what_it_does': 'calculates total accumulated change',
            'memory_trick': 'reverse the power rule',
            'simple_explanation': 'adding up infinite tiny pieces',
            'analogy': 'like finding area of weird shapes',
            'simple_purpose': 'measures total change'
        })
    elif any(word in text for word in ['quadratic', 'parabola', 'x squared']):
        concepts.update({
            'concept': 'quadratic functions',
            'explanation': 'make U-shaped curves called parabolas',
            'key_insight': 'ax² + bx + c creates parabolas',
            'formula': 'x = (-b ± √(b²-4ac))/2a',
            'formula_name': 'quadratic formula',
            'what_it_does': 'finds where parabola crosses x-axis',
            'memory_trick': 'negative b plus or minus...',
            'simple_explanation': 'solving when curve hits zero',
            'analogy': 'like finding where ball lands',
            'simple_purpose': 'solves quadratic equations'
        })
    
    # Science patterns
    elif any(word in text for word in ['photosynthesis', '6co2', 'sunlight']):
        concepts.update({
            'concept': 'photosynthesis',
            'explanation': 'plants turn sunlight into food',
            'key_insight': 'plants are solar-powered food factories',
            'formula': '6CO₂ + 6H₂O + light → C₆H₁₂O₆ + 6O₂',
            'formula_name': 'photosynthesis equation',
            'what_it_does': 'converts light energy to chemical energy',
            'memory_trick': 'carbon dioxide + water + light = sugar + oxygen',
            'simple_explanation': 'plants eating sunlight',
            'analogy': 'like a solar panel making food',
            'simple_purpose': 'feeds the plant and makes our oxygen'
        })
    elif any(word in text for word in ['dna', 'genetic', 'chromosome']):
        concepts.update({
            'concept': 'DNA',
            'explanation': 'the instruction manual for all life',
            'key_insight': 'DNA is like a recipe book in every cell',
            'formula': 'A-T and C-G base pairs',
            'formula_name': 'base pairing rules',
            'what_it_does': 'stores genetic information',
            'memory_trick': 'A always pairs with T, C always pairs with G',
            'simple_explanation': 'biological computer code',
            'analogy': 'like a blueprint for building you',
            'simple_purpose': 'tells cells what to do'
        })
    elif any(word in text for word in ['chemical', 'reaction', 'ionic', 'bond']):
        concepts.update({
            'concept': 'chemical bonding',
            'explanation': 'atoms stick together by sharing or trading electrons',
            'key_insight': 'atoms want complete outer electron shells',
            'formula': 'Na⁺ + Cl⁻ → NaCl',
            'formula_name': 'ionic bond formation',
            'what_it_does': 'creates stable compounds',
            'memory_trick': 'opposites attract, likes repel',
            'simple_explanation': 'atomic friendship through electron sharing',
            'analogy': 'like atoms holding hands',
            'simple_purpose': 'makes molecules stable'
        })
    
    # Computer Science patterns
    elif any(word in text for word in ['algorithm', 'programming', 'code']):
        concepts.update({
            'concept': 'algorithms',
            'explanation': 'step-by-step instructions for solving problems',
            'key_insight': 'algorithms are recipes for computers',
            'formula': 'input → process → output',
            'formula_name': 'algorithmic thinking',
            'what_it_does': 'breaks big problems into small steps',
            'memory_trick': 'be specific, computers are literal',
            'simple_explanation': 'teaching computers what to do',
            'analogy': 'like a cooking recipe for data',
            'simple_purpose': 'solves problems systematically'
        })
    elif any(word in text for word in ['neural network', 'machine learning', 'ai']):
        concepts.update({
            'concept': 'neural networks',
            'explanation': 'computer systems inspired by brain neurons',
            'key_insight': 'AI learns patterns from examples',
            'formula': 'weight × input + bias = output',
            'formula_name': 'neuron activation',
            'what_it_does': 'recognizes patterns in data',
            'memory_trick': 'more data = better learning',
            'simple_explanation': 'teaching computers to think like brains',
            'analogy': 'like digital brain cells working together',
            'simple_purpose': 'makes computers smart'
        })
    
    # Economics patterns  
    elif any(word in text for word in ['supply', 'demand', 'market', 'price']):
        concepts.update({
            'concept': 'supply and demand',
            'explanation': 'prices rise when demand exceeds supply',
            'key_insight': 'scarcity drives up prices',
            'formula': 'high demand + low supply = high price',
            'formula_name': 'market equilibrium',
            'what_it_does': 'determines market prices',
            'memory_trick': 'rare things cost more',
            'simple_explanation': 'popularity vs availability sets price',
            'analogy': 'like concert tickets for popular bands',
            'simple_purpose': 'balances what people want vs what exists'
        })
    
    # Default fallback with better generic content
    if not concepts:
        # Extract first meaningful noun or concept
        words = re.findall(r'\b[a-z]{4,}\b', text)
        topic = words[0] if words else 'concepts'
        concepts.update({
            'concept': topic,
            'explanation': f'understanding how {topic} work',
            'key_insight': f'{topic} are important for learning',
            'formula': 'practice + study = mastery',
            'formula_name': 'learning equation',
            'what_it_does': 'helps build knowledge',
            'memory_trick': 'repetition strengthens understanding',
            'simple_explanation': 'breaking down complex ideas',
            'analogy': 'like building blocks of knowledge',
            'simple_purpose': 'develops critical thinking'
        })
    
    # Ensure all required fields exist
    defaults = {
        "concept": "learning concepts",
        "explanation": "understanding key ideas", 
        "importance": "building knowledge",
        "key_insight": "knowledge is power",
        "formula": "study + practice = success",
        "formula_name": "learning formula",
        "what_it_does": "helps you understand",
        "memory_trick": "practice makes perfect",
        "simple_explanation": "breaking things down step by step",
        "analogy": "like connecting puzzle pieces",
        "simple_purpose": "makes learning easier"
    }
    
    for key, default_value in defaults.items():
        if key not in concepts:
            concepts[key] = default_value
    
    return concepts

def extract_key_topics(transcript):
    """Extract subject areas from transcript"""
    if not transcript:
        return ["general learning"]
    
    text = transcript.lower()
    topics = []
    
    # Subject detection
    if any(word in text for word in ['calculus', 'derivative', 'integral', 'math', 'equation', 'formula']):
        topics.append('mathematics')
    if any(word in text for word in ['chemistry', 'chemical', 'molecule', 'reaction', 'photosynthesis']):
        topics.append('chemistry')
    if any(word in text for word in ['physics', 'force', 'energy', 'motion', 'velocity']):
        topics.append('physics')
    if any(word in text for word in ['biology', 'cell', 'organism', 'evolution', 'DNA']):
        topics.append('biology')
    if any(word in text for word in ['computer', 'programming', 'algorithm', 'neural', 'AI']):
        topics.append('computer science')
    if any(word in text for word in ['economics', 'supply', 'demand', 'market', 'price']):
        topics.append('economics')
    
    return topics if topics else ["general learning"]

def create_educational_meme(template_id, concepts, topic, meme_index, chunk_variation=None):
    """Create memes that actually teach concepts while entertaining"""
    
    # Default variation if none provided
    if chunk_variation is None:
        chunk_variation = {"perspective": "general", "tone": "neutral", "focus": "basic"}
    
    perspective = chunk_variation["perspective"]
    
    # Create varied captions based on perspective and meme index
    caption_variations = {
        "beginner": {
            "gen_z_prefix": ["Starting to learn", "Getting into", "First time with", "Beginning to understand"],
            "gen_z_suffix": ["Let's do this! 💪", "We got this! 🌟", "Learning mode activated! 📚", "Here we go! ✨"],
            "roast_prefix": ["You're brand new to", "First day of", "Just discovered", "Baby steps with"],
            "roast_suffix": ["Welcome to the club 😅", "Everyone starts somewhere 🤷", "Plot twist: it gets harder 💀", "Brace yourself 😬"]
        },
        "struggling": {
            "gen_z_prefix": ["Still figuring out", "Wrestling with", "Trying to grasp", "Working through"],
            "gen_z_suffix": ["The struggle is real 😤", "Keep pushing! 💯", "We'll get there! 🎯", "Don't give up! 🔥"],
            "roast_prefix": ["You're still confused by", "Can't quite handle", "Getting lost in", "Overwhelmed by"],
            "roast_suffix": ["Maybe try easier material? 💀", "YouTube University strikes again 📺", "When in doubt, guess 🤡", "Good luck with that 😏"]
        },
        "breakthrough": {
            "gen_z_prefix": ["Finally mastered", "Just unlocked", "Finally cracked", "Successfully conquered"],
            "gen_z_suffix": ["Main character energy! 👑", "Brain cells activated! 🧠", "Level up complete! 🎮", "Knowledge unlocked! 🗝️"],
            "roast_prefix": ["Look who finally figured out", "Congratulations on understanding", "Wow, you cracked", "Amazing, you grasped"],
            "roast_suffix": ["Only took you forever 💀", "What a genius move 🙄", "PhD material right here 🎓", "Einstein is shaking 🤯"]
        }
    }
    
    var = caption_variations.get(perspective, caption_variations["beginner"])
    variation_index = meme_index % len(var["gen_z_prefix"])
    
    # Educational meme templates that embed learning
    educational_memes = {
        "m1": {  # Cool/confident - for concept mastery
            "concept_mastery": {
                "top": "WHEN YOU REALIZE",
                "bottom": concepts['key_insight'].upper()[:25],
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']}! {concepts['explanation']} {var['gen_z_suffix'][variation_index]} #LearningWin",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['concept']} until you learned {concepts['simple_explanation']} 💀🎓 {var['roast_suffix'][variation_index]} #OverthinkingThings"
            },
            "formula_power": {
                "top": concepts['formula_name'].upper()[:15],
                "bottom": concepts['formula'][:25],
                "gen_z": f"The legendary {concepts['formula_name']}! {concepts['what_it_does']} 📐✨ Memory trick: {concepts['memory_trick']} {var['gen_z_suffix'][variation_index]} #FormulaWin",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['formula_name']} when it just {concepts['simple_purpose']} 💀📊 {var['roast_suffix'][variation_index]} #FormulaPhobia"
            }
        },
        "m2": {  # Nervous/overwhelmed - for complex topics
            "topic_overwhelm": {
                "top": f"{topic.upper()[:15]} PROBLEMS",
                "bottom": "MY MENTAL STATE",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']} and questioning my life choices 😭📚 But remember: {concepts['explanation']} {var['gen_z_suffix'][variation_index]} #TopicStruggles",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['concept']} when it's just {concepts['simple_explanation']} 💀🤯 {var['roast_suffix'][variation_index]} #TopicAnxiety"
            },
            "complexity_crisis": {
                "top": "PROFESSOR EXPLAINING",
                "bottom": f"{concepts['concept'].upper()[:15]}",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']} but my brain needs the ELI5 version: {concepts['simple_explanation']} 🧠💭 {var['gen_z_suffix'][variation_index]} #BrainBuffering",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['concept']} explained like you're 5 but signed up for advanced classes 💀👶 {var['roast_suffix'][variation_index]} #AcademicReality"
            }
        },
        "m3": {  # Confused - for when concepts don't click
            "concept_confusion": {
                "top": "HOW DID WE GET",
                "bottom": f"TO {concepts['concept'].upper()[:15]}?",
                "gen_z": f"One minute we're learning basics, next we're deep in {concepts['concept']} theory 🤯📚 Remember: {concepts['explanation']} {var['gen_z_suffix'][variation_index]} #TopicJump",
                "roast": f"{var['roast_prefix'][variation_index]} one lecture and now {concepts['concept']} feels like alien language 💀👽 {var['roast_suffix'][variation_index]} #LectureSkipper"
            },
            "lost_student": {
                "top": "WAIT, WHAT'S",
                "bottom": concepts['formula_name'].upper()[:15],
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['formula_name']} but I'm still figuring out the basics 📐❓ It {concepts['what_it_does']} btw {var['gen_z_suffix'][variation_index]} #FormulaLost",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['formula_name']} while you're googling 'what is math' 💀🔍 {var['roast_suffix'][variation_index]} #MathBehind"
            }
        },
        "m4": {  # Self-deprecating - admitting knowledge gaps
            "knowledge_gap": {
                "top": "I KNOW NOTHING",
                "bottom": f"ABOUT {concepts['concept'].upper()[:12]}",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']} is beyond my current brain capacity 😅🎓 But here's what I learned: {concepts['explanation']} {var['gen_z_suffix'][variation_index]} #LearningJourney",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['concept']} but still thought advanced classes were a good idea 💀📚 {var['roast_suffix'][variation_index]} #AcademicOptimism"
            },
            "formula_clueless": {
                "top": "I'M LOST WITH",
                "bottom": concepts['formula_name'].upper()[:15],
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['formula_name']} but it actually {concepts['what_it_does']} 📐🤷 Learning: {concepts['memory_trick']} {var['gen_z_suffix'][variation_index]} #FormulaStruggles",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['formula_name']} when it just {concepts['simple_purpose']} 💀🧮 {var['roast_suffix'][variation_index]} #FormulaFear"
            }
        },
        "m5": {  # Secrecy - learning hacks
            "study_secrets": {
                "top": "DON'T TELL ANYONE",
                "bottom": f"I GOOGLED {concepts['concept'].upper()[:12]}",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']} from YouTube because it explains {concepts['explanation']} better 🤫📺 {var['gen_z_suffix'][variation_index]} #DigitalLearning",
                "roast": f"{var['roast_prefix'][variation_index]} your {concepts['concept']} education from TikTok and wonder why you're confused 💀📱 {var['roast_suffix'][variation_index]} #SocialMediaScholar"
            },
            "formula_secret": {
                "top": "NOBODY KNOWS",
                "bottom": f"I MEMORIZED {concepts['formula_name'][:12]}",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['formula_name']} and now I know it {concepts['what_it_does']} 📐✨ Memory hack: {concepts['memory_trick']} {var['gen_z_suffix'][variation_index]} #FormulaWin",
                "roast": f"{var['roast_prefix'][variation_index]} knowing {concepts['formula_name']} makes you Einstein 💀🧠 {var['roast_suffix'][variation_index]} #FormulaFlex"
            }
        }
    }
    
    # Select appropriate meme based on template and topic
    if template_id in educational_memes:
        meme_options = list(educational_memes[template_id].keys())
        selected_meme = educational_memes[template_id][meme_options[meme_index % len(meme_options)]]
    else:
        # Enhanced educational content for templates m6-m13 with variations
        fallback_options = [
            {
                "top": f"WHEN YOU REALIZE",
                "bottom": f"{concepts['key_insight'].upper()[:20]}",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']}! {concepts['explanation']} 🧠✨ The insight: {concepts['key_insight']} {var['gen_z_suffix'][variation_index]} #ConceptUnlocked",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['concept']} until you learned {concepts['simple_explanation']} 💀🎓 {var['roast_suffix'][variation_index]} #OverthinkingIt"
            },
            {
                "top": f"{concepts['formula_name'].upper()[:15]}",
                "bottom": f"{concepts['formula'][:20]}",
                "gen_z": f"The legendary {concepts['formula_name']}! {concepts['what_it_does']} 📐✨ Remember: {concepts['memory_trick']} {var['gen_z_suffix'][variation_index]} #FormulaWin",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['formula_name']} when it just {concepts['simple_purpose']} 💀📊 {var['roast_suffix'][variation_index]} #FormulaPhobia"
            },
            {
                "top": f"{concepts['concept'].upper()[:15]} EXPLAINED",
                "bottom": f"{concepts['analogy'].upper()[:20]}",
                "gen_z": f"{var['gen_z_prefix'][variation_index]} {concepts['concept']}: {concepts['explanation']} Think of it {concepts['analogy']} 🎯✨ {var['gen_z_suffix'][variation_index]} #LearningMadeEasy",
                "roast": f"{var['roast_prefix'][variation_index]} {concepts['concept']} explained {concepts['analogy']} to finally get it 💀🧠 {var['roast_suffix'][variation_index]} #SimpleExplanations"
            }
        ]
        selected_meme = fallback_options[meme_index % len(fallback_options)]
    
    return {
        "meme_template": template_id,
        "top_text": selected_meme["top"],
        "bottom_text": selected_meme["bottom"], 
        "gen_z_caption": selected_meme["gen_z"],
        "roast_caption": selected_meme["roast"]
    }

def generate_contextual_fallback_memes(transcript_chunk):
    print("--- generate_contextual_fallback_memes called ---")
    """Generate EDUCATIONAL memes that teach concepts while entertaining"""
    global _used_templates, _chunk_counter
    _chunk_counter += 1
    
    # Extract educational concepts and topics
    concepts = extract_learning_concepts(transcript_chunk)
    topics = extract_key_topics(transcript_chunk)
    primary_topic = topics[0] if topics else "general learning"
    
    # Add chunk-specific variations to prevent repetition
    chunk_variations = [
        {
            "perspective": "beginner",
            "tone": "encouraging", 
            "focus": "basic_understanding",
            "modifier": "just starting to learn"
        },
        {
            "perspective": "struggling",
            "tone": "relatable",
            "focus": "common_difficulties", 
            "modifier": "finding it challenging but"
        },
        {
            "perspective": "breakthrough", 
            "tone": "excited",
            "focus": "key_insights",
            "modifier": "finally understanding that"
        }
    ]
    
    chunk_variation = chunk_variations[(_chunk_counter - 1) % len(chunk_variations)]
    
    # Modify concepts based on chunk perspective
    varied_concepts = concepts.copy()
    if chunk_variation["perspective"] == "beginner":
        varied_concepts["explanation"] = f"starting to understand how {concepts['concept']} work"
        varied_concepts["key_insight"] = f"{concepts['concept']} are easier than they seem"
    elif chunk_variation["perspective"] == "struggling":
        varied_concepts["explanation"] = f"trying to grasp why {concepts['concept']} matter"
        varied_concepts["key_insight"] = f"{concepts['concept']} are confusing but important"
    else:  # breakthrough
        varied_concepts["explanation"] = concepts["explanation"]  # keep original
        varied_concepts["key_insight"] = f"{concepts['concept']} make perfect sense now"
    
    # Get all available templates
    all_templates = ["m1", "m2", "m3", "m4", "m5", "m6", "m7", "m8", "m9", "m10", "m11", "m12", "m13"]
    
    # Remove already used templates to ensure diversity
    available_templates = [t for t in all_templates if t not in _used_templates]
    
    # Reset if we've used too many
    if len(available_templates) < 3:
        recent_templates = list(_used_templates)[-6:] if len(_used_templates) >= 6 else list(_used_templates)
        available_templates = [t for t in all_templates if t not in recent_templates]
        _used_templates = set(recent_templates)
    
    # Select 3 different templates
    random.shuffle(available_templates)
    selected_templates = available_templates[:3]
    _used_templates.update(selected_templates)
    
    # Generate educational memes with variation
    memes = []
    for i, template_id in enumerate(selected_templates):
        # Use varied concepts and chunk-specific index
        meme_index = (_chunk_counter * 3 + i) % 10  # Ensures different combinations
        educational_meme = create_educational_meme(template_id, varied_concepts, primary_topic, meme_index, chunk_variation)
        memes.append(educational_meme)
    
    print(f"Chunk {_chunk_counter} ({chunk_variation['perspective']}): {selected_templates} - Teaching: {concepts['concept']}")
    return memes

def create_real_meme(template_name, top_text, bottom_text, output_path):
    """Create the actual meme image file"""
def create_real_meme(template_name, top_text, bottom_text, output_path):
    """Create the actual meme image file"""
    try:
        # Open and prepare image
        template_image_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), MEME_TEMPLATES[template_name])
        print(f"Attempting to open template: {template_image_path}")
        img = Image.open(template_image_path)
        print(f"Successfully opened template: {template_image_path}")
        
        if img.mode in ('RGBA', 'LA'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
            
        draw = ImageDraw.Draw(img)
        
        # Try to load Impact font
        try:
            font_path = os.path.join(os.path.dirname(__file__), '../assets/impact.ttf')
            print(f"Attempting to load font: {font_path}")
            font = ImageFont.truetype(font_path, 48)
            print(f"Successfully loaded font: {font_path}")
        except IOError:
            print("Impact font not found, falling back to default.")
            try:
                font = ImageFont.load_default(size=40)
            except:
                font = ImageFont.load_default()
        
        def draw_text_with_outline(text, position):
            x, y = position
            # Black outline
            for adj in range(-2, 3):
                for adj2 in range(-2, 3):
                    draw.text((x+adj, y+adj2), text, font=font, fill="black")
            # White main text
            draw.text((x, y), text, font=font, fill="white")
        
        # Position text on image
        top_y = max(20, img.height // 20)
        bottom_y = img.height - max(70, img.height // 10)
        
        draw_text_with_outline(top_text.upper(), (50, top_y))
        draw_text_with_outline(bottom_text.upper(), (50, bottom_y))
        
        print(f"Attempting to save meme to: {output_path}")
        img.save(output_path, "PNG")
        print(f"Successfully created educational meme: {output_path}")
        
        # Verify file existence
        if os.path.exists(output_path):
            print(f"Meme file exists at: {output_path}")
        else:
            print(f"ERROR: Meme file DOES NOT EXIST at: {output_path} after saving.")
        
        return output_path
        
    except Exception as e:
        print(f"Error creating meme {template_name}: {e}")
        return None
# Gemini-powered meme generation (backup method)
def generate_meme_battle_ideas(transcript_chunk):
    """Backup method using Gemini for meme generation"""
    model_name = 'gemini-pro'
    
    template_descriptions = {
        "m1": "Cool confident - success and mastery",
        "m2": "Nervous overwhelmed - complexity and stress", 
        "m3": "Confused uncertain - being lost",
        "m4": "Self-deprecating - admitting ignorance",
        "m5": "Secretive - keeping things quiet"
    }
    
    prompt = f"""Create 3 EDUCATIONAL memes from this transcript that actually teach concepts:

Transcript: {transcript_chunk}

Templates: {template_descriptions}

Each meme should TEACH something from the transcript while being funny. 

Return JSON with:
- meme_template: template ID
- top_text: Setup (max 8 words)
- bottom_text: Punchline with learning (max 8 words)  
- gen_z_caption: Explanation of the concept + humor
- roast_caption: Playful roast that includes the learning

Make sure memes actually EDUCATE about the transcript content!"""
    
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        cleaned_response = response.text.strip().replace('```json', '').replace('```', '')
        result = json.loads(cleaned_response)
        return result[:3]  # Return max 3 memes
        
    except Exception as e:
        print(f"Gemini generation failed: {e}")
        # Return educational fallback
        return generate_contextual_fallback_memes(transcript_chunk)