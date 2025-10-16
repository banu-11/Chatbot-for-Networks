(function(){
  function speak(text, opts={}){
    if (!('speechSynthesis' in window)) return;
    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = opts.lang || 'en-US';
    utter.rate = opts.rate || 1.0;
    utter.pitch = opts.pitch || 1.0;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utter);
  }

  function speakLetter(letter){ speak(letter, { rate: 0.9, pitch: 1.1 }); }
  function speakEncouragement(type){
    const good = ['Great job!', 'Well done!', 'Awesome!', 'You got it!', 'Fantastic!'];
    const tryAgain = ['Try again!', 'Almost!', 'Have another go!', 'You can do it!'];
    const arr = type === 'good' ? good : tryAgain;
    speak(arr[Math.floor(Math.random() * arr.length)], { rate: 1.0, pitch: 1.0 });
  }

  window.TTS = { speak, speakLetter, speakEncouragement };
})();
