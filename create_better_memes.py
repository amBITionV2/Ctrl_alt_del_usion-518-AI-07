#!/usr/bin/env python3

import os
import random
from PIL import Image, ImageDraw, ImageFont
import textwrap

def create_varied_meme_templates():
    """Create actual meme templates with varied content"""
    
    # Create directory
    os.makedirs("backend/generated_memes", exist_ok=True)
    
    # Try to use a system font, fallback to default
    try:
        font_large = ImageFont.truetype("/System/Library/Fonts/Arial Black.ttf", 36)
        font_medium = ImageFont.truetype("/System/Library/Fonts/Arial Black.ttf", 28)
        font_small = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 20)
    except:
        try:
            font_large = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 36)
            font_medium = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 28)
            font_small = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 20)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
            font_small = ImageFont.load_default()

def create_meme_with_text(template_type, top_text, bottom_text, output_path, chunk_index=0):
    """Create a meme with actual text overlay"""
    
    # Colors based on chunk index for variety
    colors = [
        ('#FF6B6B', '#4ECDC4'),  # Red-Teal
        ('#667EEA', '#764BA2'),  # Blue-Purple  
        ('#F093FB', '#F5576C'),  # Pink-Red
        ('#4FACFE', '#00F2FE'),  # Blue-Cyan
        ('#43E97B', '#38F9D7'),  # Green-Cyan
        ('#FA709A', '#FEE140'),  # Pink-Yellow
        ('#A8E6CF', '#FFD3A5'),  # Green-Orange
        ('#FD746C', '#FF9068'),  # Red-Orange
    ]
    
    color_pair = colors[chunk_index % len(colors)]
    
    # Create base image
    width, height = 500, 400
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use system fonts
    try:
        font_large = ImageFont.truetype("/System/Library/Fonts/Arial Black.ttf", 32)
        font_medium = ImageFont.truetype("/System/Library/Fonts/Arial Black.ttf", 24)
    except:
        try:
            font_large = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 32)
            font_medium = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 24)
        except:
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
    
    if template_type == "drake":
        # Create Drake-style pointing meme
        # Top section (rejection)
        draw.rectangle([0, 0, width, height//2], fill=color_pair[0])
        draw.ellipse([20, 50, 120, 150], fill='white')
        draw.text((30, 90), "❌", font=font_large, fill='black')
        
        # Bottom section (approval)  
        draw.rectangle([0, height//2, width, height], fill=color_pair[1])
        draw.ellipse([20, height//2 + 50, 120, height//2 + 150], fill='white')
        draw.text((30, height//2 + 90), "✅", font=font_large, fill='black')
        
        # Add text
        wrap_text_on_image(draw, top_text, 150, 75, width-160, font_medium, 'white')
        wrap_text_on_image(draw, bottom_text, 150, height//2 + 75, width-160, font_medium, 'white')
        
    elif template_type == "expanding_brain":
        # Create expanding brain meme with 4 levels
        section_height = height // 4
        brain_colors = ['#FF9999', '#FFCC99', '#FFFF99', '#99FF99']
        brain_sizes = [20, 30, 40, 50]
        
        for i in range(4):
            y_start = i * section_height
            draw.rectangle([0, y_start, width, y_start + section_height], fill=brain_colors[i])
            
            # Draw brain emoji or circle
            brain_size = brain_sizes[i]
            draw.ellipse([20, y_start + 20, 20 + brain_size, y_start + 20 + brain_size], fill='white')
            draw.text((25, y_start + 25), "🧠", font=font_medium, fill='black')
            
            # Add level text
            if i == 0:
                text = top_text
            elif i == 3:
                text = bottom_text
            else:
                text = f"Level {i+1} thinking..."
            
            wrap_text_on_image(draw, text, 80, y_start + 20, width-90, font_medium, 'black')
    
    elif template_type == "distracted_boyfriend":
        # Create distracted boyfriend style
        # Background gradient
        for y in range(height):
            color_mix = tuple(int(color_pair[0][i*2+1:i*2+3], 16) + 
                             (int(color_pair[1][i*2+1:i*2+3], 16) - 
                              int(color_pair[0][i*2+1:i*2+3], 16)) * y // height 
                             for i in range(3))
            draw.line([(0, y), (width, y)], fill=color_mix)
        
        # Add figures (simple representations)
        # Boyfriend
        draw.ellipse([100, 150, 140, 190], fill='brown')
        draw.text((105, 200), "👨", font=font_large, fill='black')
        
        # Girlfriend  
        draw.ellipse([200, 180, 240, 220], fill='pink')
        draw.text((205, 230), "👩", font=font_large, fill='black')
        
        # Other woman
        draw.ellipse([350, 120, 390, 160], fill='red')
        draw.text((355, 170), "💃", font=font_large, fill='black')
        
        # Add labels
        wrap_text_on_image(draw, "Me", 90, 250, 80, font_medium, 'white')
        wrap_text_on_image(draw, bottom_text, 180, 270, 100, font_medium, 'white')
        wrap_text_on_image(draw, top_text, 330, 200, 120, font_medium, 'white')
    
    else:  # Default/fallback template
        # Create a simple gradient background
        for y in range(height):
            color_val = int(255 * (y / height))
            draw.line([(0, y), (width, y)], fill=(color_val, 100, 255-color_val))
        
        # Add centered text
        wrap_text_on_image(draw, top_text, 50, height//3, width-100, font_large, 'white')
        wrap_text_on_image(draw, bottom_text, 50, 2*height//3, width-100, font_large, 'white')
    
    # Save the image
    img.save(output_path, "PNG")
    return output_path

def wrap_text_on_image(draw, text, x, y, max_width, font, fill):
    """Helper function to wrap text on image"""
    if not text:
        return
        
    words = text.split()
    lines = []
    current_line = []
    
    for word in words:
        test_line = ' '.join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                lines.append(word)
    
    if current_line:
        lines.append(' '.join(current_line))
    
    # Draw each line
    line_height = 35
    for i, line in enumerate(lines):
        # Add stroke effect
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx != 0 or dy != 0:
                    draw.text((x + dx, y + i * line_height + dy), line, font=font, fill='black')
        # Draw main text
        draw.text((x, y + i * line_height), line, font=font, fill=fill)

def generate_varied_meme_content(chunk_index, transcript_chunk):
    """Generate varied meme content based on chunk index and content"""
    
    # Different meme ideas based on chunk position
    meme_ideas = [
        # Early chunks (1-20)
        {
            "template": "drake",
            "top_texts": [
                "Reading the syllabus", "Taking notes", "Paying attention", "Understanding concepts",
                "Following along", "Being prepared", "Asking questions", "Staying focused"
            ],
            "bottom_texts": [
                "Already planning lunch", "Scrolling social media", "Daydreaming", "Checking phone",
                "Thinking about weekend", "Zoning out completely", "Planning escape route", "Mental vacation"
            ],
            "gen_z_captions": [
                "POV: Your brain during the first 5 minutes 💀",
                "Me vs Actually Learning™️ 📚",
                "The internal struggle is real 😭",
                "When you came here to learn but... 🤡"
            ],
            "roast_captions": [
                "Imagine paying thousands to daydream about TikTok 💸",
                "Your attention span said ✌️ peace out ✌️",
                "The audacity to think you'd actually focus 🤡",
                "Brain.exe has stopped working ⚠️"
            ]
        },
        
        # Middle chunks (21-50)
        {
            "template": "expanding_brain",
            "top_texts": [
                "Basic understanding", "Partial confusion", "Complete lost", "Enlightenment mode"
            ],
            "bottom_texts": [
                "Pretending to get it", "Nodding knowingly", "Fake it till you make it", "Transcendent confusion"
            ],
            "gen_z_captions": [
                "The four stages of lecture comprehension 🧠",
                "My brain cells throughout this class 💀",
                "Level up your confusion game 📈",
                "Brain evolution during lectures be like:"
            ],
            "roast_captions": [
                "Your IQ dropping in real time 📉",
                "Stupidity has levels, apparently 🤪",
                "Watch your brain cells commit ☠️",
                "The intellectual decline is fascinating 📊"
            ]
        },
        
        # Later chunks (51+)
        {
            "template": "distracted_boyfriend",
            "top_texts": [
                "New topic", "Interesting concept", "Cool example", "Fun fact",
                "Plot twist", "New chapter", "Different approach", "Fresh perspective"
            ],
            "bottom_texts": [
                "Previous confusion", "Old notes", "Earlier topic", "Past struggles",
                "Yesterday's confusion", "Last week's panic", "Previous semester", "Old stress"
            ],
            "gen_z_captions": [
                "When the prof introduces something new 👀",
                "Me abandoning my old confusion for new confusion ✨",
                "The classic academic betrayal 💔",
                "When you thought you had problems before..."
            ],
            "roast_captions": [
                "Trading one form of ignorance for another 🔄",
                "Upgrading your confusion to premium tier 💎",
                "Collecting confusions like infinity stones 💎",
                "Why understand one thing when you can understand nothing? 🤷‍♀️"
            ]
        }
    ]
    
    # Select meme category based on chunk index
    if chunk_index < 20:
        category = meme_ideas[0]
    elif chunk_index < 50:
        category = meme_ideas[1]
    else:
        category = meme_ideas[2]
    
    # Add some randomness to make each meme unique
    random.seed(chunk_index)  # Consistent but varied based on chunk
    
    if category["template"] == "drake":
        top_text = random.choice(category["top_texts"])
        bottom_text = random.choice(category["bottom_texts"])
    elif category["template"] == "expanding_brain":
        top_text = category["top_texts"][0] 
        bottom_text = category["bottom_texts"][-1]
    else:  # distracted_boyfriend
        top_text = random.choice(category["top_texts"])
        bottom_text = random.choice(category["bottom_texts"])
    
    gen_z_caption = random.choice(category["gen_z_captions"])
    roast_caption = random.choice(category["roast_captions"])
    
    # Add chunk-specific flavor
    if "#{chunk}" in gen_z_caption:
        gen_z_caption = gen_z_caption.replace("#{chunk}", f"#{chunk_index + 1}")
    if "#{chunk}" in roast_caption:
        roast_caption = roast_caption.replace("#{chunk}", f"#{chunk_index + 1}")
    
    return {
        "template": category["template"],
        "top_text": top_text,
        "bottom_text": bottom_text,
        "gen_z_caption": gen_z_caption,
        "roast_caption": roast_caption
    }

if __name__ == "__main__":
    # Test the meme generation
    for i in range(5):
        content = generate_varied_meme_content(i, f"This is dummy transcript for chunk {i+1}")
        output_path = f"backend/generated_memes/test_meme_{i+1}.png"
        create_meme_with_text(
            content["template"],
            content["top_text"], 
            content["bottom_text"],
            output_path,
            i
        )
        print(f"Created {output_path}")
        print(f"  Template: {content['template']}")
        print(f"  Caption: {content['gen_z_caption']}")
        print(f"  Roast: {content['roast_caption']}")
        print()