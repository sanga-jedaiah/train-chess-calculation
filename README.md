train-chess-calculation

This is a CLI chess calculation trainer focused on strict move-by-move verification, ensuring fully calculated lines.

History:
- protochess2.py : A 2-move beginner puzzle that uses FEN for the position, this is simply a prototype for checking correct moves and opponent responses, with mismatches being reported. [12/26/2026]
- Current State:
- protochessv0.1.py: Upgraded program, still uses FEN and CLI but added several features such as a blank input guard for checking moves, added 'Submit' and 'Redo' where you may check your line and redo it, added retries and a limit for 'tries',
used tuples for checking possible opponent's replies [12/29/2026]

Roadmap: 
v0.1: Refactor with 'for' and 'while' loops for variable-length, retry logic. 
v0.2: Integrate python-chess, engine evaluation, structured puzzle loading and other features.
v1.0: Web Interface, and more

I will be updating this and I have big plans for this project
