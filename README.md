# Fanoos
A free game for learning Arabic letters, words, numbers and good character, in English and Arabic. By Arabex Tech Solutions.

- The game: `app/src/main/assets/index.html` (all lessons are near the top of the script)
- Play online: https://arabexinternational.com/fanoos/ (the `docs` folder; run `python3 tools/sync-web.py` after changing the game)
- Android app: built by GitHub Actions on every push. Download it from the run's Artifacts.
- `fanoos-google-play` (signed .aab) is built once the secrets `KEYSTORE_B64` and `KEYSTORE_PASSWORD` exist.
- Privacy policy: `docs/privacy.html`. Store text and pictures: `store/`

Uses three.js and cannon.js (MIT), and the fonts Anek, Baloo Bhaijaan 2, Aref Ruqaa and Amiri Quran (SIL OFL).
