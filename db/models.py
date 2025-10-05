from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship, scoped_session
from datetime import datetime
import os

# Create database directory
if not os.path.exists('data'):
    os.makedirs('data')

# Database setup
Base = declarative_base()
engine = create_engine('sqlite:///data/mindsync.db', echo=False)
Session = scoped_session(sessionmaker(bind=engine))

class Reel(Base):
    __tablename__ = 'reels'
    
    id = Column(Integer, primary_key=True)
    lecture_title = Column(String(200), nullable=False)
    chunk_index = Column(Integer, nullable=False)
    transcript = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    audio_chunk_path = Column(String(500))
    upvotes = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    memes = relationship("Meme", back_populates="reel")
    
    def to_dict(self):
        return {
            'id': self.id,
            'lecture_title': self.lecture_title,
            'chunk_index': self.chunk_index,
            'transcript': self.transcript,
            'summary': self.summary,
            'audio_chunk_path': self.audio_chunk_path,
            'upvotes': self.upvotes,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'memes': [meme.to_dict() for meme in self.memes]
        }

class Meme(Base):
    __tablename__ = 'memes'

    id = Column(Integer, primary_key=True)
    reel_id = Column(Integer, ForeignKey('reels.id'))
    persona = Column(String(100))
    top_text = Column(String(200))
    bottom_text = Column(String(200))
    meme_template = Column(String(100))
    image_path = Column(String(500))
    gen_z_caption = Column(Text)
    votes = Column(Integer, default=0)

    reel = relationship("Reel", back_populates="memes")

    def to_dict(self):
        return {
            'id': self.id,
            'persona': self.persona,
            'top_text': self.top_text,
            'bottom_text': self.bottom_text,
            'image_path': self.image_path,
            'gen_z_caption': self.gen_z_caption,
            'votes': self.votes
        }

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    usn = Column(String(100), unique=True, nullable=False)
    password = Column(String(200), nullable=False)

    posts = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = 'posts'

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey('users.id'))

    author = relationship("User", back_populates="posts")

    def to_dict(self):
        return {
            'id': self.id,
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'author': 'Anonymous' # Always return anonymous
        }

def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(engine)

# Initialize database on import
init_db()