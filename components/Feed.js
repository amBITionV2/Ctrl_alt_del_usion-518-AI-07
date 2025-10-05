import React from 'react';
import LearningBite from './LearningBite';

const Feed = () => {
  const learningBites = [
    {
      id: 1,
      user: '@advikjaiswal',
      image: 'https://via.placeholder.com/600x800.png/FF69B4/000000?text=Meme+1',
      caption: 'This is a great learning bite!',
      likes: 1337,
      comments: 42,
    },
    {
      id: 2,
      user: '@gemini',
      image: 'https://via.placeholder.com/600x800.png/00FFFF/000000?text=Meme+2',
      caption: 'I am learning so much!',
      likes: 2023,
      comments: 128,
    },
  ];

  return (
    <div className="pt-16 pb-16">
      {learningBites.map((bite) => (
        <LearningBite key={bite.id} bite={bite} />
      ))}
    </div>
  );
};

export default Feed;
