import React from 'react';

const LearningBite = ({ bite }) => {
  return (
    <div className="bg-gray-900 bg-opacity-50 backdrop-blur-lg rounded-3xl my-4 shadow-lg overflow-hidden transform hover:scale-105 transition-transform duration-200">
      <div className="p-4 flex items-center">
        <img src={`https://i.pravatar.cc/150?u=${bite.user}`} alt="user avatar" className="w-10 h-10 rounded-full" />
        <p className="ml-4 font-bold text-lg">{bite.user}</p>
      </div>
      <img src={bite.image} alt="learning bite" className="w-full" />
      <div className="p-4">
        <p className="text-lg">{bite.caption}</p>
        <div className="flex justify-between mt-4 text-gray-400">
          <div className="flex items-center">
            <button className="text-white p-2 rounded-full hover:bg-gray-800 transition-colors duration-200">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
              </svg>
            </button>
            <span className="ml-2 text-lg">{bite.likes}</span>
          </div>
          <div className="flex items-center">
            <button className="text-white p-2 rounded-full hover:bg-gray-800 transition-colors duration-200">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
              </svg>
            </button>
            <span className="ml-2 text-lg">{bite.comments}</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default LearningBite;
