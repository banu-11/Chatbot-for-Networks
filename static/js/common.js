(function(){
  function $(sel, root=document){ return root.querySelector(sel); }
  function $all(sel, root=document){ return Array.from(root.querySelectorAll(sel)); }

  function getPlayerName(){
    return localStorage.getItem('playerName') || '';
  }
  function setPlayerName(name){
    localStorage.setItem('playerName', name);
  }

  function ensurePlayerName(){
    const name = getPlayerName();
    if (!name) {
      const input = prompt('Enter player name:');
      if (input) setPlayerName(input.trim());
    }
    return getPlayerName();
  }

  function showToast(text){
    let el = document.querySelector('.toast');
    if (!el) {
      el = document.createElement('div');
      el.className = 'toast';
      document.body.appendChild(el);
    }
    el.textContent = text;
    el.classList.add('show');
    setTimeout(()=> el.classList.remove('show'), 1500);
  }

  function getSessionId(){
    return sessionStorage.getItem('sessionId') || localStorage.getItem('sessionId') || '';
  }

  function setSessionId(id){
    if (!id) return;
    try {
      sessionStorage.setItem('sessionId', id);
    } catch(e) {}
    try {
      localStorage.setItem('sessionId', id);
    } catch(e) {}
  }

  async function postResult({ player_name, game_name, score, time_taken, mistakes, session_id }){
    try {
      const res = await fetch('/submit_result', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ player_name, game_name, score, time_taken, mistakes, session_id }),
      });
      return await res.json();
    } catch (e) {
      console.error(e);
      return { ok: false, error: 'Network error' };
    }
  }

  async function fetchProgress(player_name){
    const res = await fetch(`/get_progress?player_name=${encodeURIComponent(player_name)}`);
    return await res.json();
  }

  window.UI = { $, $all, getPlayerName, setPlayerName, ensurePlayerName, showToast, postResult, fetchProgress, getSessionId, setSessionId };
})();
