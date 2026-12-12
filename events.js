/* One treasure hunt for every MSP session in Nepal (owner decision, 12 Dec 2026).
   Each session is one line here; its link is .../treasure-hunt/?e=<id> and its scoreboard
   .../treasure-hunt/scoreboard.html?e=<id>. Without a known id the hunt runs as practice (nothing is saved). */
window.HUNT_EVENTS = {
  'preview':  { label: 'Preview · test round', set: 'msp-core' }
  /* next session, e.g.: 'tot2': { label: 'ToT 2 · Day 1 · <date>', set: 'msp-core' }; mark a finished session closed: true */
};
window.HUNT_PROJECT = 'msp-nepal';
window.HUNT_KEY = 'AIzaSyBKS555zMiBEyQ2UALIwTEhGpEXZFN45nw';
