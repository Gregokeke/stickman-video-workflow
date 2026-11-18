# Start here — sixteen-reference stickman workspace

The [reference catalog](REFERENCE-PROJECTS.md) now lists sixteen browsable projects, including [Reference 14, Collagen — The Hidden Scaffold](20-Project-14-Collagen-The-Hidden-Scaffold/REFERENCE-SETUP.md), [Reference 15, Superfoods — Cellular Energy](21-Project-15-Superfoods-Cellular-Energy/REFERENCE-SETUP.md), and [Reference 16, Chosen Company](22-Project-16-Chosen-Company/REFERENCE-SETUP.md). Collagen includes its final MP4. Superfoods can be rendered locally using its README. The [instructor guide](04-Workflow-and-Animation/Instructor-Guide.md) includes the supplied downward-pointing pose.

Updated 30 October 2026. Every meaningful component from the original outer workspace is listed directly in this repository. Iron, Oxygen and Real Energy is reference 7; the bouncy package is a separate supporting study.

1. Import all files and run `python3 tools/verify_workspace.py`. All seven ZIPs are ordinary repository files. Resolve missing or incorrect file bytes.
2. Read README.md, STUDY-CATALOG.md and the ENTIRE `04-Workflow-and-Animation/workflow.md`. This is the single authoritative standalone workflow; dated section 24 clarifies the current layout and count. Historical copies inside project ZIPs do not override it.
3. Read every current animation, original-motion, micro-explanation, instructor and sound guide in that folder. Inspect the poses, scene examples and red-zone canvas. Extract `05-Visual-References.zip` there and inspect every supplied reference image/selection guide.
4. Extract ALL SEVEN project ZIPs into separate writable locations. For references 6 and 7, install their normal dependencies (including Pillow and FFmpeg) and run the bundled `python restore_assets.py` first; it restores byte-identical working WAVs and pixel-identical original-resolution PNGs. The included final MP4s play without that step. Read all included documentation, design, storyboard, source, asset/provenance, narration, timing/captions, sound cues and production/QA records. Follow each project's own README and lockfile. Preserve internal paths.
5. Review all seven complete videos with sound and inspect transitions/held frames. Review the original motion reference, every micro-explanation excerpt and all bouncy study media, including the current 22-second demo, three source clips, compilation and prior nine-second sample.
6. Read both bouncy study MDs and its study/editable-project READMEs and DESIGN. Inspect the HTML/GSAP source, bundled dependencies, effect-generation source and reports. It is a supporting study, not reference 8 or a global bounce requirement.
7. Extract the sound library, read its README/index/manifest/provenance and audition with Listen.html. All 72 sounds have WAV/MP3 pairs; those are formats, not 144 distinct effects.
8. Make a phrase/time/source map for each project and document its distinct lessons. State what was actually read, watched, heard, inspected and run; do not claim that an inventory proves study. Resolve unavailable media/tools before calling setup complete.
9. Establish the project-specific runtime. Existing source art/audio suffice for reference inspection; do not regenerate speech or images simply to preview them.
10. Then plan the current user's script/recording and brief. Preserve narration and endings, maintain clear hierarchy, expressive acting, varied fluid motion, useful micro explanations, precise targeting and motivated sound. Keep source and matching final output portable.

The first six compact viewing videos remain unchanged; the seventh retains its supplied 1080×1920 final render. Every project ZIP still contains its exact matching MP4. Old release reports and setup notes are retained under `archive-metadata/v1.0.0/` for provenance, not current setup.



## Current additions — 2 November 2026

Before planning/generation, read workflow sections 27–31, [Style-References.md](04-Workflow-and-Animation/Style-References.md), the actual approved A/D PNGs and [Five-Project-Motion-Study.md](04-Workflow-and-Animation/Five-Project-Motion-Study.md). Ordinary characters are flat, with scene-appropriate hair/clothing or hairless/plain-stickman variants; anatomy bodies are hairless/unclothed stylized stickmen, never realistic human bodies; explanatory props are visibly 3D. ElevenLabs is text-to-speech only. Transcription/alignment and duration measurement stay local; use the existing effects library. New checks cover visible-source emergence, independently working parts, settled spacing, transition collisions and moving-target presenter pointing. This is additive guidance, not a replacement for full study or a change to the seven numbered projects.

Character-variation clarification (2 November): preserve the same rounded body shape/composition and proportions across variants. Ordinary characters may be hairless, and normal stickman illustrations are allowed. For two-character scenes, use one hairless and one haired figure for distinction unless the current brief requires otherwise. A/D establish the family, not compulsory hair or clothing; anatomy bodies remain hairless and unclothed.


## Twelve-reference setup — 2 November 2026

This supersedes earlier seven-project and ZIP-only setup counts: import/study all **12** projects in [REFERENCE-PROJECTS.md](REFERENCE-PROJECTS.md). References 1–7 retain their ZIPs and videos. References 8–12 are fully expanded folders with all original source/art/audio/documents and complete final MP4s directly in Git; no ZIP extraction, LFS or restoration step is needed for those five. Use their REFERENCE-SETUP.md and original README/lockfiles. The original five ZIP containers were above 100 MiB, but every member is below the per-file limit, so no media conversion was necessary. Read all included files and review all final videos with sound as before; record truthful study/runtime notes. Workflow snapshots in expanded project folders are historical, just like snapshots inside older ZIPs. The single canonical workflow governs. Bouncy/micro studies remain supporting material. Run the updated workspace verifier, which checks all twelve renders and the five complete member-level import audits. Existing seven projects, documents and sound library remain preserved.


## References 1–6 are also browsable — 2 November 2026

The twelve-project set now has **11 directly browsable source projects**: references 1–6 under each existing numbered folder's `source/`, and references 8–12 directly in folders 14–18. Reference 7 retains its existing ZIP layout. All seven original project ZIPs remain unchanged as optional download/backups; no project has been renumbered.

Use [REFERENCE-PROJECTS.md](REFERENCE-PROJECTS.md) to open the right source folder. References 1–5 were extracted byte-for-byte. Reference 6 has every packed archive member preserved plus its three working WAVs restored byte-for-byte and 73 PNGs restored with exact original-resolution RGBA pixels/alpha. The ready-to-edit `source/` needs no restore command; the optional ZIP still has its original restoration requirement. No video has been recompressed or retimed; the original six retain their existing compact viewing copies, not newly created full-quality masters.

[BROWSABLE-REFERENCE-AUDIT.json](BROWSABLE-REFERENCE-AUDIT.json) records preservation and restored assets. Import and study the browsable sources and matching complete final videos. Older seven-ZIP/five-expanded setup wording is historical where it differs from this layout. The canonical workflow and all production instructions still govern.


## All twelve references now have browsable source — latest layout, 2 November 2026

Reference 7 (**Iron, Oxygen and Real Energy**) is now browsable under [source/](12-Project-7-Iron-Oxygen-Real-Energy/source/), too. All twelve projects have ordinary source folders: references 1–7 under source/ in their existing numbered directories; references 8–12 directly in folders 14–18. See [REFERENCE-PROJECTS.md](REFERENCE-PROJECTS.md).

Reference 7 preserves all 174 ZIP members byte-for-byte and additionally includes its three byte-identical restored working WAVs and 70 pixel-identical original-resolution PNGs, including alpha. PNG encoding bytes can differ without visual loss. Both 6 and 7 are ready to use from source/ without restoration; their unchanged optional ZIPs retain their original helper requirement. Original archives and videos remain unchanged. BROWSABLE-REFERENCE-AUDIT.json now covers references 1–7. This supersedes previous reference-7-ZIP-only setup wording.


## Thirteen references — The Subtle Manipulator added, 2 November 2026

The complete **The Subtle Manipulator** project is now **reference 13**, in [19-Project-13-The-Subtle-Manipulator/](19-Project-13-The-Subtle-Manipulator/). All 99 original files, including the unchanged final video, artwork, narration, timings, source, design notes and provenance, are directly browsable. No restoration or recompression is needed. Existing references 1–12 keep their numbers and files; the workspace now has **13 finished reference projects, all with browsable source**. The original ZIP backups for 1–7 remain available.

Study Subtle Manipulator for expressive acting and varied connected choreography; use current canonical workflow/style/anatomy/transcription/QA rules. A sample's source reuse history or lack of presenter/micro explanations does not override a new brief. Import/study all thirteen; supporting original-motion, micro and bouncy studies remain separate. See [REFERENCE-PROJECTS.md](REFERENCE-PROJECTS.md) and its source-folder REFERENCE-SETUP.md. This supersedes earlier twelve-reference counts without removing earlier projects or instructions.
