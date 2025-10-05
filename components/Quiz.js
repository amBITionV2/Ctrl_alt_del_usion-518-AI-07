import React from 'react';

const Quiz = () => {
  return (
    <div className="p-4">
      <div className="relative h-96">
        <div className="absolute inset-0 bg-gradient-to-r from-lime-400 to-green-500 rounded-2xl shadow-lg flex items-center justify-center p-8 text-center">
          <p className="text-2xl font-bold text-white">What is the derivative of x^2?</p>
        </div>
      </div>
      <div className="flex justify-center mt-4">
        <button className="bg-white text-black font-bold py-2 px-8 rounded-full shadow-lg">Swipe</button>
      </div>
    </div>
  );
};

export default Quiz;
