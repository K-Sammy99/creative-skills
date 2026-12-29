# Creative skills for Claude

Nine skills by [K. Sammy](https://github.com/K-Sammy99), built with Claude. Each one has a promo video made with its own method and a ready-to-paste prompt.

| Skill | What it does | Watch | Download | Prompt |
|---|---|---|---|---|
| **[Style Atlas](plugins/style-atlas/skills/style-atlas/SKILL.md)** | Picks and applies the right look from 21 design styles for any product. | [Video](videos/style-atlas-promo.mp4) | [style-atlas.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/style-atlas.skill) | [Prompt](prompts/style-atlas.md) |
| **[Hero Intro](plugins/hero-intro/skills/hero-intro/SKILL.md)** | Introduces products, features or teams in a superhero-style title sequence. | [Video](videos/hero-intro-promo.mp4) | [hero-intro.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/hero-intro.skill) | [Prompt](prompts/hero-intro.md) |
| **[Question Setter](plugins/question-setter/skills/question-setter/SKILL.md)** | Sets fair questions on any subject, checks the facts and sums, and corrects mistakes. | [Video](videos/question-setter-promo.mp4) | [question-setter.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/question-setter.skill) | [Prompt](prompts/question-setter.md) |
| **[Scroll World](plugins/scroll-world-site/skills/scroll-world-site/SKILL.md)** | Builds websites where scrolling carries the visitor through a 3D place. | [Video](videos/scroll-world-promo.mp4) | [scroll-world-site.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/scroll-world-site.skill) | [Prompt](prompts/scroll-world-site.md) |
| **[Punchline Promo](plugins/punchline-promo/skills/punchline-promo/SKILL.md)** | Makes short promos: confident setup, sudden fail, cut to credits, clear message. | [Video](videos/punchline-promo.mp4) | [punchline-promo.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/punchline-promo.skill) | [Prompt](prompts/punchline-promo.md) |
| **[Logo Reveal](plugins/logo-reveal/skills/logo-reveal/SKILL.md)** | Turns the logo you have into a short film. Seven looks, matched to your kind of organisation. | [Video](https://github.com/K-Sammy99/creative-skills/raw/main/videos/logo-reveal-promo.mp4) | [logo-reveal.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/logo-reveal.skill) | [Prompt](prompts/logo-reveal.md) |
| **[Launch Teaser](plugins/launch-teaser/skills/launch-teaser/SKILL.md)** | Turns your photos and clips into a coming-soon or event film. Seven looks. | [Video](https://github.com/K-Sammy99/creative-skills/raw/main/videos/launch-teaser-promo.mp4) | [launch-teaser.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/launch-teaser.skill) | [Prompt](prompts/launch-teaser.md) |
| **[Portrait Reveal](plugins/portrait-reveal/skills/portrait-reveal/SKILL.md)** | Draws a person in pencil, then turns the drawing into the real photo. Three looks. | [Video](https://github.com/K-Sammy99/creative-skills/raw/main/videos/portrait-reveal-promo.mp4) | [portrait-reveal.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/portrait-reveal.skill) | [Prompt](prompts/portrait-reveal.md) |
| **[Skit Cuts](plugins/skit-cuts/skills/skit-cuts/SKILL.md)** | Writes, plans and edits short comedy skits from phone clips. Two formats. | [Video](https://github.com/K-Sammy99/creative-skills/raw/main/videos/skit-cuts-promo.mp4) | [skit-cuts.skill](https://github.com/K-Sammy99/creative-skills/raw/main/downloads/skit-cuts.skill) | [Prompt](prompts/skit-cuts.md) |

## Apps promoted with these skills

| App | What it is | Videos |
|---|---|---|
| **[PORCIA](https://porcia-projects.vercel.app)** | Plans a project and splits the work fairly | [Realistic promo](https://github.com/K-Sammy99/creative-skills/raw/main/videos/porcia-promo-real.mp4), [Animated promo](https://github.com/K-Sammy99/creative-skills/raw/main/videos/porcia-promo.mp4) |
| **[Wonderland Seasons](https://wonderland-seasons.vercel.app)** | Celebrates the whole Christian year | [Journey](https://github.com/K-Sammy99/creative-skills/raw/main/videos/wonderland-seasons-journey.mp4), [Carol gag](https://github.com/K-Sammy99/creative-skills/raw/main/videos/wonderland-seasons-carol-gag.mp4) |

## Install

**In the Claude app:** download a `.skill` file above and upload it where you manage your skills. If your app does not accept it, rename it to end in `.zip`. Menus and availability depend on your plan and organization.

**In Claude Code:**

```
claude plugin marketplace add K-Sammy99/creative-skills
claude plugin install style-atlas@k-sammy-creative-skills
```

Swap `style-atlas` for `hero-intro`, `question-setter`, `scroll-world-site`, `punchline-promo`, `logo-reveal`, `launch-teaser`, `portrait-reveal` or `skit-cuts`.

## Needs

Style Atlas and Question Setter need nothing extra (the question checker uses plain Python). The video tools need Chrome, FFmpeg, and Python with `playwright`, `numpy`, `scipy` and `Pillow`. Launch Teaser, Portrait Reveal and Skit Cuts also use `opencv-python`, and include their own fonts. Scroll World loads three.js from a public library site.

## Credits

- **Creator and creative director:** [K. Sammy (@K-Sammy99)](https://github.com/K-Sammy99)
- **Writing, design, code, animation, music and editing:** Claude
- **Ideas that started it:** the list of 21 styles by @Bé Nọc Ds; Exam Prep Kit by Reuben Amuzu. Nothing was copied from them.
- **PORCIA corridor scene:** made with AI, using Kling. The people are not real.
- **Tools:** Chrome, FFmpeg, Python, three.js, open-licensed fonts

- **People in the Launch Teaser, Portrait Reveal and Skit Cuts films:** made with AI, using Kling. They are not real, and the name Ama Darko is invented.
- **Sample photos:** coffee by Rachel Michetti for Pikolo Espresso Bar, rocket by SpaceX, both public domain (CC0), from scikit-image
- **Inside the new skills:** three.js (MIT), OpenCV face finder data (its licence is in the file), Fontsource fonts (SIL Open Font License)

Dawn, Halo Five, Sola and every logo and name in the new films (Adom Hill School, Kiosk Corner, Harrow & Hale, Pinga, Volt Nights, Bean & Bay, Volta Works, Study Hall) are invented.

## Licence

MIT. See [LICENSE](LICENSE).
