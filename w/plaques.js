/* Founding Warrior plaques: which plaques are switched on, and where each one goes when scanned.

   Every plaque's QR code opens innerwarrior.app/w/NNN (for example /w/007). Until a plaque is listed here,
   its page shows "This plaque is waiting to be awakened."

   To switch ONE plaque on, add a line inside PLAQUES, for example:
       '007': '/sage/',
   To switch EVERY plaque on at once, put an address in ALL_PLAQUES, for example:
       var ALL_PLAQUES = '/sage/';
   A line in PLAQUES wins over ALL_PLAQUES, so one plaque can go somewhere special.
   Addresses can be a page on this site ('/sage/') or a full link ('https://...').
   To switch a plaque off again, delete its line (or empty ALL_PLAQUES).

   Changes show within about 10 minutes of merging. Anyone can type /w/001 to /w/050, so never put a
   one-person secret (like a personal discount code) on the page a plaque opens. */

var ALL_PLAQUES = '';

var PLAQUES = {
  // '001': '/sage/',
};
