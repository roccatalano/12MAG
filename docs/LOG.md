# 12MAG log (history)

The old HANDOVER.md, moved here unchanged on 18 Nov 2026. Newest notes are mostly near the top, but the order is mixed. For the current state read `docs/HANDOVER.md`.

**17 Nov 13:36 (Rocco): CFAT follow-up resources ON HOLD.** Students don't have access to Jacaranda, so a reference-only follow-up sheet won't work for them. Options discussed: (A) 1-page sheet of Jacaranda references, (B) booklet with the Jacaranda questions copied in verbatim + solutions. Don't build either until Rocco says. Ch 1 CFAT 'fu' references already exist (12/14/15 questions).

**17 Nov 13:30 (Rocco):** CFAT 1.1.1–1.1.3 signed off: status Final on the planner (cfats[].status 'Final', material status 'ready'; no ledger overlap). Unit details → CFATs now nests by chapter (from the CFAT id), each CFAT with Student copy + Solutions rows. Unit details tidied: no SAC dates, no lesson counts, no source line, no revision booklets; Unit resources shortened (Ch 1 workbook has Student/Solutions copies).

# 12MAG handover — 15 Nov 2026 (updated 15:55)

**17 Nov (slides standard):** Chapter 1 decks S1–S5 are DONE in the new slide standard (`tools/deck/z10/HOWTO.md`, approved by Rocco) and replace the old decks: `lessons/S1-slides.html` … `S5-slides.html` + PDFs (built by `tools/deck/z10/s#_build.py` on the new library `tools/deck/z10/lib/`). Chapter file `lessons/Ch1-slides.html` (+ `.pdf`, S1–S5 tabs, lazy-loaded) by `tools/deck/z10/chapter.py`; linked from the AoS 1 resources in `planner/unit-plan.json` (replaces the old merged `Ch1 slides`). See "17 Nov — slide standard" at the end.

**16 Nov 19:30 (CFAT 1.1.x solutions):** Solutions copies for CFAT 1.1.1–1.1.3 built (Draft): `tools/cfat/ch1/solutions.py` reads the unchanged student copies (`lessons/CFAT-1.1.x.html`) and injects red answers (MC: red ✓ + one-line why in the source line; boxplot and normal-curve answers drawn in red by `figs.py`) → `lessons/CFAT 1.1.x (..) solutions.html/.pdf` (2 pages each, same as the student copies), on G: and the planner cards. Answers from Edrolo U3&4 worked solutions, checked by hand; 1.1.2 Q7b (shape of July/May) has no Edrolo answer, so it is our own. CFAT follow-ups for Ch 1 not done.
**16 Nov 19:08 (AoS3 #22):** Chapter 11 test (Draft): `tools/test/ch11/build.py` → `lessons/Ch11 test` (+ solutions, 5 pages each, /25): Mathspace Ch 7 topic assessment Q9 (MC), Q17, Q18 + worksheet top-ups 7.10 Q5, Q12, 7.11 Q8, 7.12 Q5, Q6; on G: and the gm12-ch11-test card; 8 ledger rows. No Leslie item. `tools/test/details.py` chapter regex fixed (it broke in worktrees named ch11).
**16 Nov 16:55 (AoS4 #21):** Chapter 14 test (Draft): `tools/test/ch14/build.py` → `lessons/Ch14 test(.html/.pdf)` + solutions (8 pages each, /35): Mathspace Ch 9 topic assessment Q1, 2, 6–9, 11–20 verbatim (Q3–5, Q10 are in the Ch13 test), figures cropped at 300 dpi; on G: and the gm12-ch14-test card; 16 ledger rows. That was the last AoS 4 task.

**16 Nov (AoS2 #23):** Chapter 8 test (Draft): `tools/test/ch8/build.py` → `lessons/Ch8 test` + solutions (Mathspace Ch 6 topic assessment, 20 Qs /40, 6 pages each), on G: and the gm12-u3-l46 card; tests.json + 20 ledger rows. **AoS 2 queue finished** (a scheduled AoS2 runner claimed #22 at 19:13 in parallel; if it also built a Ch8 booklet, keep one).
**16 Nov (AoS2 #22):** Chapter 8 revision booklet (Draft): `tools/revision/ch8/` (crop.py, qdata.py, build.py from ch14) → `lessons/Ch8-revision-booklet(-solutions)` (23 pages each: 33 MC from Insight GM1 U3 (loans/annuities + finance solver sections) + 11 SA from GM2 U3, /68, sections 8A–8I), on G: and the gm12-u3-l46 card. Next AoS 2 task: #23 Ch 8 test.
**16 Nov 16:22 (AoS2 #21):** Lesson l45 (8I) built (Draft): `tools/deck/gm12-u3-l45/` (build.py, worksheet.py, shoot.py, img/q16.png) → `lessons/8I slides` (20 slides: Do Now 2026 NHT E1 Q24, 2026 E1 Q15, 2025 E2 Q7a (93%), 2026 NHT E2 Q2a; APK Cambridge U1&2 1A #3 only (1F #14 burnt in l21); Examples 30–32 + You trys Edrolo 6E WE1a, YT-8I-31, YT-8I-32; CAS finance-solver (Edrolo 6E WE3a); exits VCAA 2016 E1 Q21 (50%), 2021 E2 Q6a–c (59/47/38%)) and `8I worksheet`/solutions (3 pages), on G: and the planner card. 8I has no self-study video URL yet. Next AoS 2 task: #22 Ch 8 revision booklet.

**16 Nov 15:55 (AoS4 #20):** Chapter 14 revision booklet (Draft): `tools/revision/ch14/` (crop.py with multi-segment crops, qdata.py, build.py with a new 'sx' whole-question box) → `lessons/Ch14-revision-booklet(-solutions)` (28 pages each: 26 MC from Insight GM1 U4 + 13 SA from GM2 U4, sections 14A–14E), on G: and the gm12-ch14-test card. Booklet is long (big scans, whitespace beside tall MC crops): could be tightened. Next AoS 4 task: #21 Ch 14 test.

**16 Nov 15:18 (AoS2 #20):** Lesson l44 (8H) built (Draft): `tools/deck/gm12-u3-l44/` (build.py, worksheet.py, shoot.py) → `lessons/8H slides` (19 slides: Do Now 2025 E1 Q24 (52%; replaces 2026 E1 Q23, which is 8H content), 2026 E1 Q14, 2026 E2 Q11, 2026 NHT E2 Q1e; APK VCAA 2020 E2 Q7a (94%) only (1B #6 burnt in l20; Q7b burnt in l32); Examples 27–29 + You trys Edrolo 6C WE1a, YT-8H-28, YT-8H-29; CAS finance-solver (N = 1, FV = −PV); exit VCAA 2021 E1 Q24 (33%)) and `8H worksheet`/solutions (2 pages), on G: and the planner card. 8H has no self-study video URL yet. Next AoS 2 task: l45 (8I).
**16 Nov 15:06 (AoS2 #19):** Lesson l43 (8G) built (Draft): `tools/deck/gm12-u3-l43/` (build.py, worksheet.py, shoot.py, img/) → `lessons/8G slides` (18 slides: Do Now 2025 E1 Q22 (68%), 2026 E1 Q13, 2026 NHT E2 Q8ai, 2026 E2 Q7; APK VCAA 2016 E2 Q6c adapted (29%) only (Cambridge U1&2 1B #7 already burnt in l21); Examples 25–26 + You trys YT-8G-25 and Edrolo 6B WE3; CAS finance-solver (two stages); exit VCAA 2016 E2 Q7b (8%)) and `8G worksheet`/solutions (3 pages), on G: and the planner card. 8G has no self-study videos in videos.json yet (slide shows blank cards). Next AoS 2 task: l44 (8H).
**16 Nov 14:16 (AoS3 #20):** Lesson 11E (Leslie matrices) slides (24) + 5-page guided worksheet, Draft, in lessons/ and on G:. New reusable helper `tools/deck/leslie.py` draws life cycle diagrams. No exit task (no VCAA Leslie reprints in Edrolo).
**16 Nov 14:22 (AoS2 #18):** Lesson l42 (8F) built (Draft): `tools/deck/gm12-u3-l42/` (build.py, worksheet.py, shoot.py, img/) → `lessons/8F slides` (23 slides: Do Now 2025 NHT E1 Q19, 2026 E1 Q12, 2026 NHT E2 Q7, 2026 E2 Q6; APK Cambridge U1&2 3I #26 only (exam APK VCAA 2017 E2 Q6a was already burnt in l34); Examples 21–24 + written You trys YT-8F-21…24; CAS finance-solver (solve for I%); exits VCAA 2018 E2 Q6bi (48%), 2017 E2 Q7b (26%), 2021 E2 Q9a–b (21%/8%)) and `8F worksheet`/solutions (5 pages), on G: and the planner card.

**16 Nov 14:05 (AoS4 #18):** Lesson 14D built (Draft): `tools/deck/gm12-u4-14d/` (build.py, worksheet.py, crop.py, figs.py with wtab(), shoot.py) → `lessons/14D slides` (24 slides: Do Now 2023 E1 Q38, 2025 E1 Q13, 2023 E2 Q14a, 2023 E2 Q9c (Q9d was invalidated); APK VCAA 2021 E2 Q2a (shortest path); Examples 10–11 + You trys Edrolo 8I WE1–4; exits VCAA 2020 E1 Q6, 2018 E2 Q3a–d, 2021 E1 Q6) and `14D worksheet`/solutions (5 pages), on G: and the planner card; 8 ledger rows used. Next AoS 4 task: 14E.

**16 Nov 13:43 (AoS3 #19):** Lesson 11D built (Draft): `tools/deck/gm12-u4-11d/` (build.py, worksheet.py, shoot.py, fig/ crops) → `lessons/11D slides` (16 slides: Do Now 2023 E1 Q32 (replaces 2024 E1 Q32, which is 11D content), 2025 E1 Q15, 2024 E2 Q12a, 2023 E2 Q10a; APK Cambridge U1&2 4H #19; Example 8 + You try Edrolo 7I WE3; CAS T × ans + B; exit VCAA 2017 E1 Q7) and `11D worksheet`/solutions (3 pages), on G: and the planner card; ledger updated. Next AoS 3 task: 11E.

**16 Nov 13:14 (AoS4 #17):** Lesson 14C built (Draft): `tools/deck/gm12-u4-14c/` (build.py, worksheet.py, figs.py with ptab() precedence tables, crop.py, shoot.py) → `lessons/14C slides` (22 slides: CFAT 4.14.1; Do Now 2025 E1 Q39, 2024 E1 Q28, 2024 NHT E2 Q14a, 2025 E2 Q8b; APK VCAA 2018 E1 Q4 (paths); Examples 7–9 + You trys Edrolo 8H WE2, WE4, WE3; exits VCAA 2017 E2 Q4a, 2020 E2 Q5a) and `14C worksheet`/solutions (4 pages), on G: and the planner card; 7 ledger rows used. Next AoS 4 task: 14D.

**16 Nov 13:03 (AoS4 #16):** Lesson 14B built (Draft): `tools/deck/gm12-u4-14b/` (build.py, worksheet.py, figs.py with bip() bipartite graphs + cm() cost matrices with covering lines, shoot.py) → `lessons/14B slides` (25 slides: Do Now 2025 E1 Q36, Q20, 2024 E2 Q14a, 2025 E2 Q4a; APK Cambridge U1&2 8B #5 + VCAA 2017 E1 Q3; Example 6 + Hungarian algorithm from Cambridge's text, You trys Edrolo 8G WE1–3; exits VCAA 2016 E1 Q1, 2020 E2 Q2, 2018 E1 Q8) and `14B worksheet`/solutions (5 pages), on G: and the planner card; ledger updated. Next AoS 4 task: 14C.

**16 Nov 13:25 (AoS2 #16):** Lesson l40 (8D) built (Draft): `tools/deck/gm12-u3-l40/` → `lessons/8D slides` (23 slides: CFAT 2.8.1; Do Now 2026 E1 Q24, Q8, 2026 NHT E2 Q5a, 2026 E2 Q4a; APK Cambridge U1&2 3C #8 + VCAA 2020 E2 Q9a (Edrolo-adapted, 64%); Examples 15–17 + You trys Edrolo 6D WE2a–b, WE2c, YT-8D-17; exits VCAA 2020 E1 Q25 (79%), 2021 E1 Q23 (31%)) and `8D worksheet`/solutions (4 pages), on G: and the planner card. NB: AoS2 queue task 17 (l41, 8E) had been marked done by the AoS3 runner's 11B note by mistake; reset to todo. Next AoS 2 task: l41 (8E).

**16 Nov 12:21 (AoS2 #15):** Lesson l39 (8C) built (Draft): `tools/deck/gm12-u3-l39/` → `lessons/8C slides` (26 slides: Do Now 2026 NHT E1 Q22, 2026 E1 Q4, 2026 E2 Q10a, Q3b; APK Cambridge U1&2 3E #11 + VCAA 2021 E2 Q7a; Examples 10–14 + You trys (Edrolo 6A WE1, YT-8C-11, 6B WE2, YT-8C-13, 6F WE2); exits VCAA 2016 E1 Q22, 2017 E1 Q23) and `8C worksheet`/solutions (6 pages), on G: and the planner card; 8 ledger rows marked used. Next AoS 2 task: l40 (8D).

**16 Nov 12:05 (AoS3 #16):** Lesson 11A built (Draft): `tools/deck/gm12-u4-11a/` (build.py, worksheet.py, shoot.py, fig/ crops) → `lessons/11A slides` (21 slides: Do Now 2025 E1 Q25, 2023 E1 Q15, 2025 E2 Q11b, 2024 E2 Q2cii; APK Cambridge U1&2 4G #16 + VCAA 2019 E2 Q2b, Q3a; Examples 1–2 + You trys Edrolo 7I WE2a, 7G WE4 (transition matrices filled column by column); CAS matrix-entry; exit VCAA 2017 E2 Q2a,b) and `11A worksheet`/solutions (4 pages), on G: and the planner card; 7 ledger rows marked used. Next AoS 3 task: 11B.

**16 Nov 11:30 (AoS2 #13):** Lesson l37 (8A) built (Draft): `tools/deck/gm12-u3-l37/` (build.py, worksheet.py, shoot.py) → `lessons/8A slides` (27 slides: Do Now 2026 E1 Q17, Q2, 2026 E2 Q8a, Q1a; APK Cambridge U1&2 3H #22 + VCAA 2017 E2 Q5c; Examples 1–5 + You trys (YT-8A-1/2/5 written, Edrolo 6F WE1a/b); CAS recursion-sequence; exits VCAA 2018 E1 Q17, Q18, 2021 E1 Q22) and `8A worksheet`/solutions (4 pages), on G: and the planner card; 8 ledger rows marked used. Next AoS 2 task: l38 (8B).

**16 Nov 11:16 (AoS2 #12):** CFAT follow-ups for Ch 8: Jacaranda U3&4 (2023) 7.2–7.6 exercises on every CFAT 2.8.1/2.8.2 question (`fu`) + `followUp` lists in unit-plan.json. Jacaranda has no 'find the loan rate' question, so 2.8.1 Q6 points to the nearest Finance Solver practice (7.3 Q13–14).

**16 Nov 10:55 (AoS4 #12):** Chapter 14 cards prefilled (`tools/prefill_ch14.py`): gm12-u4-14a … 14e Do Now, APK, Examples + You trys, exits; 2 written You trys (YT-14A-4, YT-14A-5: Cambridge Ex 4–5 have no Edrolo match); 14E has no APK (no U1&2 prerequisite); 40 ledger rows. Next AoS 4 task: #13 CFATs for Ch 14.

**16 Nov 10:47 (AoS4 #11):** Chapter 14 planned: `tools/plan_ch14.py` fills gm12-u4-14a … 14e (titles, LIs, SCs, Study Design, coursework by Cambridge exercise heading). Split unchanged (5 lessons). Next AoS 4 task: #12 prefill Ch 14 cards.

**16 Nov 10:45 (AoS3 #12):** Chapter 11 planned: `tools/plan_ch11.py` fills gm12-u4-11a … 11e (titles, LIs, SCs, Study Design, coursework by Cambridge exercise section). Split unchanged (5 lessons). Next AoS 3 task: prefill Ch 11 cards.

**16 Nov 10:37 (AoS4 #10):** Chapter 13 test + solutions built (Draft): `tools/test/ch13/build.py` → `lessons/Ch13 test` + `solutions` (Mathspace Ch 8 graphs and networks topic assessment, all 20 Qs, + Mathspace Ch 9 Q3–5 and Q10 shortest path, verbatim, /45, 8 pages each; figures cropped from the PDFs). On G: 01 Lesson materials and the gm12-ch13-test card; 24 ledger rows. **Chapter 13 queue finished**; next AoS 4 task: plan Ch 14.





- **16 Nov 19:30 — AoS 3 finished**: all 22 AoS 3 queue tasks (Ch 10 + Ch 11) are done. The runner could not switch off its own scheduled task "12MAG AoS 3 runner" (permission denied): please turn it off; until then each run just finds no work and stops.

- **16 Nov 19:49 (AoS4 runner):** AoS 4 queue finished (all 21 tasks done). Could not turn off the "12MAG AoS 4 runner" scheduled task (permission check refused): Rocco, please switch it off; until then each hourly run just stops.



## START HERE — handoff 16 Nov 2026, 8:50 pm

**Site:** https://roccatalano.github.io/12MAG/planner/ (capital MAG; the repo was renamed, lowercase gives "Site not found"). "↻ Get latest" button in the top bar reloads past any cached copy. GitHub Pages builds are fine (checked in the repo's Actions tab).

**Scheduled tasks:** none. Rocco deleted all the old "12MAG … runner" tasks on 16 Nov. Work is done in chat (agents if needed).

**Content state:** every lesson, CFAT (+ follow-ups), revision booklet and chapter test for Ch 1–14 is built (Draft). Done 16 Nov evening: Ch 8 booklet + test, Ch 11 test (no 11E/Leslie question), Ch 14 test, CFAT 1.1.1–1.1.3 solutions (1.1.2 Q7b answer is ours). Content changes to fit 2027: tests merged (Ch 1+2, Ch 3+4, Ch 5 …), check lessons are "catch-up + coursework check" (tests are formative, shown with the CFATs), the two 5B lessons merged (gm12-u3-l18 removed). Course = 65 lessons.

**Planner tabs**
- **Course plan (17 Nov): date-free vertical list** of chapter cards per AoS (Unit details card first; SAC dates now only on the Year plan tabs), click a chapter for its suggested lessons + formative assessments. The year tabs do the calendar.
- **2027 overview:** week-by-week calendar. Lessons per week by student days (5 = 3, 3–4 = 2, 1–2 = 1). Spare slots named SAC revision / Exam revision; after-school SACs and redemptions share the week's middle card (2/3 lesson, 1/3 red panel); a week with no lessons gets one wide card (e.g. "Unit 3 trial exam week").
- **2027 classes:** teacher picker (All · Mrs Hamilton · Mr Duker (2 classes) · Mr Catalano), day grid, 4 sessions a day (3 on Wed). Data `planner/years/2027-timetable.json`, `slots` EMPTY.

**2027 dates (planner/years/2027.json):** step-up 19 Nov–2 Dec 2026 (6 lessons: Ch 1 in 5 + 2A–2B). Terms: T1 28 Jan–25 Mar, T2 12 Apr–25 Jun, T3 12 Jul–17 Sep, T4 4–14 Oct (last Y12 class 14 Oct). Essendon campus only. Blocked: Study Camp 10–12 Feb, 5 Mar, Labour Day, 24 Mar PT interviews, 7–10 Jun Unit 3 trial exams, 11 Jun, King's Birthday, 15 Jun, GAT 17 Jun, 3 Sep, 15 Sep PT interviews, practice exams 4–6 Oct. SACs: AoS 1 Part 1 Wed 14 Apr + Part 2 Wed 21 Apr (after school), Part 3 in class (Thu 22 Apr); AoS 2 Wed 2 Jun; AoS 3 Wed 4 Aug; AoS 4 Wed 8 Sep. Redemptions after school 1 week later: Thu 29 Apr, Wed 9 Jun (OK in trial exam week, Rocco), Wed 11 Aug, Thu 16 Sep (OK, Rocco). Semester 2 (AoS 3–4) from Wed 16 Jun. VCE exams 26 Oct–17 Nov (GM dates TBA). Spare: AoS 1 = 1 (revision before each SAC part), AoS 2 = 2, AoS 3 = 3, AoS 4 = 3.

**Next**
1. **Timetables:** Rocco will upload the 3 teachers' timetables. Fill `slots` in `2027-timetable.json` ({classId: {date: [session numbers]}}) for every school day of step-up + T1–T4 (skip blocked days, check the EKC planner), then compare each class's count with the 65 lessons and report shortfalls.
2. **Bound reference entries** for Ch 2–14 (none built; `tools/bref/`).
3. **Review** (all Draft). From the 16 Nov audit: VCAA 2020 E2 Q4aii used twice (S3 exit + 5B APK); ~8 sibling-part reuses; 44 written You trys (16 in Ch 8); no exits 2I/4A/11E; no APK l08/14E; no CFAT 2I/8D/8F/8G; Ch 13 SD wording; RF-5.2 on no card; ledger naming; S2–S5 decks old style; 59/69 videos draft; Ch 1 CFAT follow-ups; merged test lessons may be too long (/67).
4. Later: Course plan date-free; SAC tasks to write; Unit 4 SAC marks; Study Camp maths session (would add a Term 1 lesson).

## 16 Nov 2026 (night) — 5B lessons merged
- Rocco: gm12-u3-l17 (moving means) + l18 (centring) merged into one 5B lesson (l18 removed; both decks and worksheets kept on the l17 card). 5E is now the last Term 1 lesson; Term 2 Week 1 = Ch 5 catch-up + check, then SAC revision before Part 1. AoS 1: 28 lessons, 1 spare.

## 16 Nov 2026 (evening) — 2027 year plan dates in
- `planner/years/2027.json` filled from the EKC School Planner 2027: terms, Step-up (19 Nov–2 Dec 2026, 6 lessons), blocked days, SAC dates (AoS 1 Parts 1–3 T2 W1–2; AoS 2 Wed 2 Jun; AoS 3 Wed 4 Aug; AoS 4 Wed 8 Sep, T3 W9 (Rocco: earlier, to leave time for redemptions and exam-prep set-up)). Rocco: only the Essendon campus days count; the Term 1 parent–teacher day (Wed 24 Mar) is student-free.
- Rocco, 16 Nov: Ch 3 and Ch 4 tests merged into one check lesson (on the Ch 4 card: both papers + both revision booklets). Then (Rocco) Ch 1 and Ch 2 tests merged too (on the Ch 2 card, with CFAT 1.1.3): tests are now Ch 1+2, Ch 3+4, Ch 5. AoS 1 has a revision lesson before each SAC part. Unit 4 (AoS 3–4) is Semester 2 only: anchor 'Semester 2 starts' Wed 16 Jun holds AoS 3 until then (3 Unit 3 buffers after the AoS 2 SAC).
- Rocco: timetable days unknown until 2027, so the planner now has a weekly mode (`lessonRule`): full 5-day week = 3 lessons, any shorter week = 2. Anchors can be `afterSchool` (takes no lesson), `inClass` (takes one), `window` (teaching time per AoS is shown above the year plan).
- Result: AoS 1 29 lessons (1 spare + 3 between SAC parts); AoS 2 17 (2 spare); 3 Unit 3 buffers before Semester 2; AoS 3 16 (4 spare); AoS 4 14 (3 spare); 8 lessons after the AoS 4 SAC (redemptions, exam prep).

## 16 Nov 14:58 — AoS4 #19: 14E Crashing lesson (Draft)
- `lessons/14E slides` (20 slides: CFAT 4.14.2 → Do Now ×4 → Learn → Ex 12 → Edrolo 8J WE1 → Learn (cost) → Ex 13 → Edrolo 8J WE2 → exits VCAA 2017 E2 Q4c, 2020 E1 Q10, 2021 E2 Q4c) + `14E worksheet` (4 pages, student + solutions). Build: `tools/deck/gm12-u4-14e/`. On G: and the planner card.

## 16 Nov 14:37 — AoS3 #21: Chapter 11 revision booklet (Draft)
`lessons/Ch11-revision-booklet(.html/.pdf)` + solutions, built by `tools/revision/ch11/build.py` (crops in `crops/`, segmentation in `seg_g1.json`/`seg_g2.json`). Insight GM1 Transition matrices MC Q1–14 + GM1 matrices Q24, Q29 (held back from Ch 10) and GM2 Transition matrices SA Q1–11, one section per subchapter 11A–11E. Shared MC stems shown once, groups kept together (GM1 Q4 and Q9–10 sit in 11D with their 11D partners). Answers from Insight's notes. On G: as `Ch11 revision booklet(.pdf)` / `... solutions.pdf`; on the gm12-ch11-test card.

## 16 Nov 13:06 — AoS3 #18: Lesson 11C done (Draft)
- `lessons/11C slides` (31 slides, CFAT 3.11.1 first) + `11C worksheet` / `solutions` (7 pages), HTML+PDF, copied to G: 01 Lesson materials. Build: `tools/deck/gm12-u4-11c/`.
- Do Now 2023 E1 Q27 freed (asks for long-term state = new content) → 2024 E1 Q25. Exits in original VCAA wording with report %.
## 16 Nov 13:10 — AoS2 #17: lesson l41 (8E) built (Draft)
8E slides (22) + guided worksheet/solutions (3 pages) in lessons/ and on G: 01 Lesson materials; planner card materials added; ledger rows for l41 marked used. Exit % from 2021 reports (E1 Q19 44%, E2 Q8b 27%). Do Now 2026 items: no % (report not out).

## 16 Nov 12:42 — AoS3 #17: Lesson 11B (Draft)
11B slides (16) + 3-page guided worksheet (student + solutions), HTML+PDF, on G: and the planner card. Do Now: VCAA 2024 E1 Q31, Q2, 2024 E2 Q10a, 2024 NHT E2 Q12a; APK Cambridge U1&2 4G #17; Example 3 / Edrolo 7G WE3; exit VCAA 2019 E1 Q8 (15%). No CAS (none on the card). Next: 11C.

## 16 Nov 11:55: AoS2 #14 done (Draft)
- 8B lesson (gm12-u3-l38): `lessons/8B slides.html/.pdf` (24 slides) + `8B worksheet` / `solutions` (3 pages); on G: 01 Lesson materials; planner card materials + ledger rows updated. Build: `tools/deck/gm12-u3-l38/`.
## 16 Nov 12:02 — AoS4 #15: lesson 14A (Flow problems) made (Draft)
Slides `lessons/14A slides.html/.pdf` (28 slides) + guided worksheet (7 pages, student + solutions), on G: `01 Lesson materials` and the gm12-u4-14a card. Build: `tools/deck/gm12-u4-14a/`. Do Now/APK/exits as prefilled (9 ledger rows now 'used'). Note for later 14x lessons: directed graphs drawn with net.py need unique arrow-marker ids per svg (see `_u()` in gm12-u4-14a/figs.py), else arrowheads disappear.

## 16 Nov 11:31 — AoS3 #15: CFAT 3.11.x follow-ups
Jacaranda 8.7 exercise questions on every CFAT 3.11.1/3.11.2 question (fu) + followUp lists (tools/cfat/ch11/followups.py). Next AoS 3: #16 lesson 11A.

## 16 Nov 11:27 — AoS4 #14
CFAT 4.14.1–4.14.3 follow-ups (Jacaranda U3&4 10.2–10.5) on the planner; script tools/cfat/ch14/followups.py. Next AoS4: lesson 14A.
## 16 Nov 11:26 — AoS3 #14: CFATs for Chapter 11 (Draft)
CFAT 3.11.1 (11A-11B: 7G Q1, 7I Q1, 7G Q4, 7G Q2, 7G Q5, 7I Q2) on the 11C card; CFAT 3.11.2 (11C-11E: 7H Q1, 7H Q5, 7I Q7, 7G Q10, 7H Q4, 7I Q8, 7G Q12, 7G Q13) on the Ch 11 test card. Built by tools/cfat/ch11 (crop.py → build_html.py); ledger rows added; on G:. Note: Edrolo 7I Q7–11 are 11D content (index says 11B). Next: task 15 (Jacaranda follow-ups).

## 16 Nov 11:24 — AoS3 #13: Chapter 11 cards prefilled (runner)
Examples 1–13 with Edrolo You trys (7G, 7H, 7I); Cambridge Ex 10–13 (Leslie) have written You trys YT-11E-10…13 (planner/written-youtrys.json). Do Now, APK, exits reserved in tools/ledger_manual.csv (35 rows). 11E has no exit task (no VCAA Leslie reprints in Edrolo). New CAS skill `matrix-recurrence` (Draft). Script: tools/prefill_ch11.py. NB the GitHub repo is now roccatalano/12MAG (old URL redirects).
## 16 Nov 11:14 — AoS4 #13: CFATs for Chapter 14
- CFAT 4.14.1 (14A-14B, 13 marks, start of 14C), 4.14.2 (14C-14D, 12 marks, start of 14E), 4.14.3 (14E, 10 marks, start of Ch 14 test): Edrolo U3&4 8E, 8G-8J exercise questions only, graphs/tables cropped (tools/cfat/ch14/crop.py), student + solutions HTML+PDF, Draft; on the planner cards (tools/cfat/ch14/planner.py), ledger_manual (21 rows), G: 01 Lesson materials.

## 16 Nov 10:48 — AoS2 #11 CFATs for Chapter 8 (Draft)
CFAT 2.8.1 (8A-8B-8C, start of l40) and CFAT 2.8.2 (8E-8H-8I, start of l46), student + solutions, HTML + PDF, built by tools/cfat/ch8/. Edrolo U3&4 6A–6F exercise questions only. 8D, 8F, 8G have no Edrolo exercise questions, so they are not in a CFAT. Follow-ups (Jacaranda) are task 12.

## 16 Nov 10:52 — AoS2 #10: Chapter 8 cards prefilled (runner)
l37–l45 (8A–8I) now have LIs, SCs, Study Design, key vocab, Do Now ×4, APK, Examples 1–32 with You trys (16 written: see Decisions log), exits, CAS (new `finance-solver`, Draft), coursework and videos (draft). Script: `tools/prefill_ch8.py`. Next AoS2 task: #11 CFATs for Ch 8.

**16 Nov 10:33 (AoS3 #10):** Ch 10 revision booklet + solutions built (Draft): `tools/revision/ch10/` (build.py; seg.py + mk.py crop each Insight question from the scanned pages; crops/) → `lessons/Ch10-revision-booklet` (+ solutions, 20 pages each): Insight GM1 Unit 4 'Matrices and their applications' MC Q1–30 (Q24, Q29 = transition matrices, left for Ch 11) + GM2 Q1–9, sections 10A–10G; on G: and the Ch 10 test card. seg.py/mk.py are reusable for the Ch 11 booklet (Insight 'Transition matrices' sections). Next AoS 3 task: Ch 10 test.
**16 Nov 10:28 (AoS2 #9):** Chapter 7 test built (Draft): `tools/test/ch7/build.py` → `lessons/Ch7 test` + `solutions` (Mathspace Ch 5 depreciation and interest topic assessment, all 20 Qs verbatim, /39, 5 pages each), on G: 01 Lesson materials and the l36 card (it had a stray Ch2 test link: replaced). `planner/tests.json` re-run; 20 ledger_manual rows. **Chapter 7 queue finished**; next AoS 2 task: prefill Ch 8 cards.

**16 Nov 10:15 (AoS2 #7):** Lesson l34 (7F) built (Draft): `tools/deck/gm12-u3-l34/` (build.py, worksheet.py, shoot.py) → `lessons/7F slides` (27 slides: Do Now 2023 E1 Q18, 2025 NHT E1 Q21, 2024 E2 Q5a, 2026 E2 Q8c; APK Cambridge U1&2 3H #23 + VCAA 2020 E1 Q26; Examples 28–32 + Edrolo You trys; CAS effective rate; exits VCAA 2020 E1 Q24, Q28, 2017 E2 Q6) and `7F worksheet`/solutions (4 pages), on G: and the planner card; 9 ledger rows marked used. Next AoS 2 task: Ch 7 revision booklet.

**16 Nov 10:00 (AoS4 #8):** Lesson 13F built: `tools/deck/gm12-u4-13f/` (build.py, worksheet.py, figs.py, shoot.py) → `lessons/13F slides` (24 slides, 38-page PDF) + `13F worksheet` / `solutions` (4 pages each), Draft, on the card and G: 01 Lesson materials. Checklist #15 answer (23) worked out with Prim (no printed answer found). Next AoS4 task: Ch 13 revision booklet.

**16 Nov 10:12 (AoS3 #9):** Lesson 10F-10G built (Draft): `tools/deck/gm12-u4-10f10g/` (build.py, worksheet.py, shoot.py, fig/ = 2024 E1 Q13 time series crop) → `lessons/10F-10G slides` (33 slides: CFAT 3.10.2; Do Now 2025 E1 Q27, 2024 E1 Q13, 2025 NHT E2 Q11b, 2023 E2 Q1bi; APK Cambridge U1&2 4F #14, #15 + VCAA 2019 E1 Q7 (adapted); Examples 28–32 + You trys; CAS C + C²; exits VCAA 2018 E1 Q4, 2020 E1 Q3, 2017 E1 Q5, 2021 E2 Q2) and `10F-10G worksheet`/solutions (7 pages), on G: and the planner card; 11 ledger rows marked used. Next AoS 3 task: Ch 10 revision booklet.
**16 Nov 09:39 (AoS3 #8):** Lesson 10E built (Draft): `tools/deck/gm12-u4-10e/` (build.py, worksheet.py, shoot.py, fig/ = 2025 E2 Q6 time series crop) → `lessons/10E slides` (32 slides: Do Now 2025 E1 Q26, 2026 E1 Q1, 2023 E2 Q9b, 2025 E2 Q6a; APK Cambridge U1&2 4D #11, 4E #12 + VCAA 2017 E2 Q1ci; Examples 24–27 (27 over two slides) + You trys; CAS 4 + Edrolo 7D WE1b; exits VCAA 2018 E1 Q1, 2020 E2 Q2, 2016 E1 Q3) and `10E worksheet`/solutions (4 pages), on G: and the planner card; 10 ledger rows marked used. Next AoS 3 task: lesson 10F-10G.
**16 Nov 09:15 (AoS3 #7):** Lesson 10D built (Draft): `tools/deck/gm12-u4-10d/` (build.py, worksheet.py, shoot.py, fig/ = 2024 E1 Q8 + 2026 E2 Q5 scatterplot crops) → `lessons/10D slides` (35 slides: CFAT 3.10.1; Do Now 2024 E1 Q26, 2024 E1 Q8, 2024 E2 Q9c, 2026 E2 Q5b; APK Cambridge U1&2 4D #7, #9 + VCAA 2020 E1 Q2; Examples 17–23 + You trys; CAS 3; exits VCAA 2017 E2 Q1a, 2018 E1 Q2) and `10D worksheet` (+ solutions, 5 pages), on G: and the planner card. 10C files now on G: too. Next AoS 3 task: lesson 10E.

**16 Nov 09:07 (AoS4 #6):** Lesson 13C built (Draft): `tools/deck/gm12-u4-13c/` (build.py, worksheet.py, figs.py, shoot.py, fig/ = Cambridge Ex 8 road map, VCAA 2024 E2 floor plan, 2025 E1 life-cycle crops) → `lessons/13C slides` (26 slides incl. CFAT 4.13.1 timer, PDF 41 pages) + `13C worksheet` (+ solutions, 4 pages), copied to G: 01 Lesson materials; card materials added; 10 ledger rows marked used. `walk()` in figs.py draws a given walk as red arrows (net.py now colours arrowheads per edge colour and takes `padx`). Edrolo vs Cambridge 'Eulerian trail' convention logged in Decisions. Next AoS4 task: lesson 13D-13E.
**16 Nov 09:15 (AoS2 #5):** Lesson l32 (7B, 7D) built (Draft): `tools/deck/gm12-u3-l32/` (build.py with a reusable `plot()` for graphs of sequence terms, worksheet.py with `gplot()`, shoot.py, img/ = 2025 E1, 2025 E2, 2023 E2 figure crops) → `lessons/7B-7D slides` (43 slides: Do Now 2025 NHT E1 Q17, 2025 E1 Q9, 2025 E2 Q2b, 2023 E2 Q3e; APK Cambridge U1&2 1A #5, #4 + VCAA 2016 E2 Q5a; Examples 7–12, 19–22 + Edrolo You trys; CAS; exits VCAA 2019 E1 Q19, 2020 E2 Q7b, 2019 E2 Q7a) and `7B-7D worksheet`/solutions (8 pages: paged layout leaves gaps under big boxes). Copied to G: 01 Lesson materials; card + ledger updated. Next AoS 2 task: l33 (7C, 7E).

**16 Nov 02:43 (AoS3 #6):** Lesson 10C built (Draft): `tools/deck/gm12-u4-10c/` (build.py, worksheet.py, shoot.py, fig/ = 2025 E2 Q4 scatterplot crop) → `lessons/10C slides` (30 slides: Do Now 2023 E1 Q29, 2025 E1 Q8, 2024 E2 Q9a, 2025 E2 Q4e; APK Cambridge U1&2 4B #3, 4C #6 + VCAA 2021 E2 Q1b original wording; Examples 11–16 + You trys; CAS 2; exits VCAA 2019 E1 Q1, 2016 E1 Q1) and `10C worksheet`/solutions (4 pages). Planner card + ledger updated. **Not yet copied to G:** the desktop disconnected at copy time.
**16 Nov 02:25 (AoS4 #5):** Lesson 13A-13B built (Draft): `tools/deck/gm12-u4-13a13b/` (build.py, worksheet.py, figs.py, shoot.py, fig/ = VCAA floor plan + road map crops) → `lessons/13A-13B slides` (33 slides, PDF 55 pages) + `13A-13B worksheet` (+ solutions, 6 pages), copied to G: 01 Lesson materials; card materials added. NEW reusable helper `tools/deck/tpl/net.py`: `net()` draws graphs/networks (loops, multiple/curved edges, weights, arrows, faces; edges highlightable with data-hi and revealable with data-show) and `amat()` draws adjacency matrices; use it for the rest of Ch 13–14. tpl.js: class `hx` (a faded, dashed "removed" edge that survives the end-of-slide highlight reset). Graphs are redrawn with the same vertices/edges as the source (Cambridge/Edrolo/VCAA). 13A/13B videos.json links are still blank. Next AoS4 task: lesson 13C.
**16 Nov 02:22 (AoS3 #5):** Lesson 10A-10B built: `lessons/10A-10B slides` (39 slides, Do Now ×4, APK ×3, Examples 1–10 + You trys, CAS matrix entry, exits VCAA 2018 E2 Q1 and 2017 E1 Q6) and `10A-10B worksheet` (+ solutions, 6 pages), Draft, on G: and the planner card. New reusable `tools/deck/mx.py` (matrices with brackets, labels, highlightable cells) for the rest of AoS 3. Next AoS 3 task: lesson 10C.

**16 Nov 02:17 (AoS2 #4):** Lesson l31 (7A) built: `tools/deck/gm12-u3-l31/` → `lessons/7A slides` (29 slides) + `7A worksheet`/solutions (3 pages), Draft, copied to G: 01 Lesson materials. You trys for Ex 3/5 remapped (Decisions log). Next AoS 2 task: l32 (7B, 7D).

**16 Nov 01:44 (AoS4 #3):** CFAT 4.13.1 (13A-13B), 4.13.2 (13C-13E), 4.13.3 (13F) built in `tools/cfat/ch13/` (Edrolo 8A, 8B, 8C, 8D, 8F exercise questions, graphs cropped from the PDF; answers from Edrolo answer pages; 'answers may vary' drawings given as edge lists). On the 13C, 13F and Ch 13 test cards; files in lessons/ and on G: 01 Lesson materials. Draft. Next: CFAT follow-ups (Jacaranda).

**16 Nov 01:40 (AoS3 #4):** CFAT 3.10.1–3.10.3 follow-ups: every question now has a skill, subchapter and 'Follow-up if wrong' (Jacaranda Topic 8 exercises, 8.2–8.6) in `planner/unit-plan.json` (`tools/cfat/ch10/followups.py`). Jacaranda has no transpose exercise question. Next AoS 3 task: lesson 10A-10B.


**16 Nov 01:33 (AoS4 #2):** Ch 13 cards prefilled (`tools/prefill_ch13.py`): Examples 1–13 with Edrolo You trys (none written), APK (Cambridge U1&2 Ch 8 checklist + Edrolo U1&2 7A–7F exam Qs), Do Now, exits (Edrolo 8A–8D, 8F), no CAS, videos (draft); 36 ledger rows. Next AoS 4 task: CFATs for Ch 13.

**16 Nov 01:28 (AoS3 #2):** Ch 10 cards prefilled (`tools/prefill_ch10.py`): Examples 1–32 with You trys (7 written: YT-10B-8, 10B-10, 10C-15, 10C-16, 10D-19, 10E-24, 10F-30 in `planner/written-youtrys.json`), APK, Do Now, exits (Edrolo 7A–7F), CAS skills matrix-entry / matrix-operations / matrix-det-inverse (Draft, not yet checked against CAS guides), videos (draft); 48 ledger rows. Next AoS 3 task: CFATs for Ch 10.

**16 Nov 01:25 (AoS3 #1):** Chapter 10 planned: lessons now `gm12-u4-10a10b` (10A-10B), `gm12-u4-10c`, `gm12-u4-10d`, `gm12-u4-10e`, `gm12-u4-10f10g` (10F-10G) with titles, learning intentions, success criteria, Study Design points and coursework (`tools/plan_ch10.py`). Next AoS 3 task: prefill the Ch 10 cards.

**16 Nov 01:18 (AoS2 runner, #1):** Chapter 7 cards l31–l34 prefilled (`tools/prefill_ch7.py`): Do Now, APK, Examples + You trys, exits, CAS (3 new skills, Draft), coursework, videos (draft); 4 written You trys; 38 ledger rows. Next: CFATs for Ch 7.

**15 Nov 22:26 (Ch5 runner):** Chapter 5 test + solutions built (`tools/test/ch5/build.py`, Mathspace time series topic assessment, 20 Qs /47, Draft; on G: in 01 Lesson materials). **Chapter 5 queue is finished**; the 'Ch 5 runner' scheduled task is turned off.

**15 Nov 22:58 (planner layout, Rocco):** Course plan = lessons stacked vertically + a 'Formative assessments' column per chapter (CFATs in lesson order, then the chapter test). CFAT details now live on the CFAT cards (removed from lesson cards). Chapter test cards have 'Test details' from `planner/tests.json`: re-run `python3 tools/test/details.py` after changing a test. Ch 1 test entry fixed to 'to make' (it pointed at the Ch 2 files).

Read `CLAUDE.md` first (rules, item index, **slide template rules**), then this file. The full to-do list is `docs/TODO.md`.
Repo: `roccatalano/12MAG` (GitHub Pages: roccatalano.github.io/12mag/ → `planner/`). Rocco's dashboard repo `roccatalano/teaching-dashboard-2027` is read-only unless he asks.
Push: `git -c push.negotiate=true push origin HEAD`. G: drive is reached through the desktop-app bridge (stage files to read; commit files to write; can't move/rename/delete).





- **15 Nov 22:23 (Ch5 runner, task 10):** Chapter 5 revision booklet + solutions (Draft): `tools/revision/ch5/` (qdata.py, crop.py, mk.sh builds PDFs), `lessons/Ch5-revision-booklet*.html/.pdf`, on G: as `Ch5 revision booklet(.pdf)`. Insight GM1 time series Q1–22 + GM2 Q1–6; SA in one-column layout. Planner: added to the gm12-u3-ch5-test card (its Chapter test entry still points at Ch2 test: task 11 will replace it). Insight print errors handled: GM1 Q18 table moved from under Q16; GM2 Q2c missing equation added from Insight's worked solution (labelled adapted); GM2 Q3e 'Table 4' typo noted.
- **15 Nov 22:15 (Ch5 #9):** l22 (5E trend lines and forecasting) built: `lessons/5E slides` (26 slides, CFAT 1.5.2 slide after the exit) + `5E worksheet`/solutions (4 pages), Draft, copied to G: 01 Lesson materials. APK 7E #10 (burnt in l10) dropped. Next Ch5 tasks: revision booklet, test.
- **15 Nov 22:01 (Ch5 #8):** l21 (5D calculating seasonal indices + deseasonalising) built: `lessons/5D deseasonalising slides` (21 slides) + worksheet/solutions (3 pages), Draft, copied to G: 01 Lesson materials. APK 1B #6 (burnt in l20) → 1B #7. Next Ch5 task: l22 (5E).

## 16 Nov 10:39 — AoS3 #11 Chapter 10 test
Ch10 test + solutions (`tools/test/ch10/build.py`, 17 Qs /27) from the Ch 10 items of the Mathspace Ch 7 matrices topic assessment; Q9, 17, 18 (transition) are free for the Ch 11 test. On the gm12-ch10-test card and G:. Draft.

## 16 Nov 10:32 — AoS4 #9: Ch13 revision booklet (Draft)
- `tools/revision/ch13/` (crop.py → crops of Insight GM1/GM2 Unit 4 pages; qdata.py; mk.sh). 22 MC + 7 SA in sections 13A–13F, 17 pages each copy. Solutions for drawing parts (2c, 3c, 4b, 5biii) refer to Insight's diagrams. On the gm12-ch13-test card and on G:.

## 16 Nov 10:13 — AoS2 #8: Chapter 7 revision booklet (Draft)
- `tools/revision/ch7/` (copied from ch5): Insight GM1 Q1–14 (MC) + GM2 Q1–9 (SA), first recursion section only; sections 7A–7E (7F: none in Insight). Student + solutions, 11 pages each, in `lessons/` and on G: as `Ch7 revision booklet(.pdf)`. Added to the gm12-u3-l36 card. GM1 Q10–11 stem detail added from Insight's solution (labelled adapted).
- NB the l36 card's 'Chapter test' entry still points at Ch2 test files: task 9 replaces it.

## 16 Nov 09:37 — AoS4 #7: lesson 13D-13E built (Draft)
- `lessons/13D-13E slides` (21 slides) + `13D-13E worksheet` / `worksheet solutions` (4 pages), copied to G: 01 Lesson materials; planner card gm12-u4-13d13e updated; ledger rows marked used.
- Build: `tools/deck/gm12-u4-13d13e/` (figs.py adds `dtable()` for Edrolo's Dijkstra table, and ring/label helpers for the Cambridge graphical method). Next AoS4 task: lesson 13F.
## 16 Nov 09:42 — AoS2 runner: lesson l33 (7C, 7E)
7C-7E slides (41) + guided worksheet/solutions (8 pp), Draft, on G: and the l33 card. Do Now/APK/exits as on the card; ledger rows marked used. Written You trys YT-7E-26/27 used.

## 16 Nov 01:58 — AoS4 #4: CFAT 4.13.x follow-ups
Each Ch 13 CFAT entry now has a `followUp` list of Jacaranda U3&4 (2023) Topic 9 exercise questions by Edrolo skill (`tools/cfat/ch13/followups.py`). Next AoS4 task: lesson gm12-u4-13a13b slides + worksheet.

## 16 Nov 01:40 — AoS2 #3: CFAT 2.7.x follow-ups
Each CFAT 2.7.1/2.7.2 question now has a Jacaranda U3&4 (2023) follow-up (exercise 5.2–5.5 / 6.2–6.6 + Q numbers) in its 'Follow-up if wrong' column, plus a `followUp` list per CFAT. Next AoS 2 task: lesson l31 (7A) slides + worksheet.

## 16 Nov 01:32 — AoS2 #2: Chapter 7 CFATs
- `tools/cfat/ch7/` → `lessons/CFAT 2.7.1 (7A-7B-7D)` (l33 card) and `CFAT 2.7.2 (7C-7E-7F)` (l36 card), student + solutions, HTML + PDF, 2 pages each, Draft; copied to G: 01 Lesson materials. 20 Edrolo exercise items burnt in `tools/ledger_manual.csv`.
## 16 Nov 01:34 — AoS3: Chapter 10 CFATs (Draft)
CFAT 3.10.1 (10A-10C), 3.10.2 (10D-10E), 3.10.3 (10F-10G) built in `tools/cfat/ch10/` (Edrolo 7A-7F exercise questions; each question cropped from the Edrolo PDF so matrices stay verbatim; answers from Edrolo answer pages). On the 10D, 10F-10G and Ch 10 test cards; files in lessons/ and on G: 01 Lesson materials. Next: CFAT follow-ups (Jacaranda).

## 16 Nov 01:12 — AoS 4 runner: Chapter 13 planned
Lessons gm12-u4-13a13b (Graphs, networks and adjacency matrices), 13c (Exploring and travelling), 13d13e (Shortest paths and Dijkstra’s algorithm), 13f (Trees and minimum connector problems): titles, learning intentions, success criteria, SD dot points, coursework by skill. Split unchanged. Next: AoS4 #2 prefill.

## 15 Nov 21:49 — Ch5 #7: lesson l20 (5D seasonal indices) built (Draft)
`tools/deck/l20/` (build.py, worksheet.py, figs.py, shoot.py) → `lessons/5D seasonal indices slides` (24, CFAT 1.5.1 slide first), `5D seasonal indices worksheet` (+ solutions, 3 pages), copied to G: 01 Lesson materials. APK 1A #2 burnt → 1B #6. Files named '5D seasonal indices …' (l21 shares 5D: use '5D deseasonalising …'). 5D video link still blank.

## 15 Nov 21:32 — Ch5 #6: lesson l19 (5C moving medians) built (Draft)
`tools/deck/l19/` (build.py, worksheet.py, figs.py with `mmed()` and `tsm()` = ts plot + revealable median crosses/guides) → `lessons/5C slides` (20), `5C worksheet` (+ solutions, 3 pages), copied to G: 01 Lesson materials. APK = VCAA 2020 E2 Q3b (original); 2E #10 burnt → dropped. 5C video links still blank.

**15 Nov 21:07 (Ch4 runner #6):** l15 (4D) built: `lessons/4D slides` (20) + `4D worksheet` (3 pp) + solutions, Draft, copied to 01 Lesson materials. Next Ch4 tasks: revision booklet, test.

## 15 Nov 21:17 — Ch5 #5: lesson l18 (5B centring) built (Draft)
`tools/deck/l18/` (build.py, worksheet.py, figs.py with `mmc()` centred means) → `lessons/5B centring slides` (22), `5B centring worksheet` (+ solutions, 3 pages), copied to G: 01 Lesson materials. Do Now 1 swapped to VCAA 2026 NHT E1 Q14 (2023 E1 Q15 was centring = new content; freed). APK = VCAA 2020 E2 Q4aii (original). CAS moving-means steps now include centring (Draft). 5B video link still blank.

## 15 Nov 21:12 — Ch4 #7: Chapter 4 revision booklet (Draft)
- `tools/revision/ch4/` (build.py copied from ch3; qdata.py, crop.py) → `lessons/Ch4-revision-booklet(.html/.pdf)` + `-solutions` (8 pages each); G: `01 Lesson materials\Ch4 revision booklet*.html/.pdf`. Draft on the Ch 4 check card. Insight GM1 Q5, 15, 16, 21, 22, 26, 27, 31, 32 + GM2 Q12, Q15 (GM2 Q13 log-scale histogram left out: Ch 1 content).
- NB for Ch4 #8: the Ch 4 check card's 'Chapter test' entry still points at the Ch 2 test files (stale copy); replace it when the Ch 4 test is built.

## 15 Nov 20:57 — Ch3 #7: Chapter 3 test (Draft) · Chapter 3 queue finished
`tools/test/ch3/build.py` → `lessons/Ch3 test` + `Ch3 test solutions` (HTML + PDF, 4 pages, /28) from the Mathspace Ch 3 topic assessment regression questions; transformation questions left for Ch 4. On G: and the Ch 3 check card. All Chapter 3 queue tasks are done; the '12MAG Ch 3 runner' scheduled task is turned off.

- **15 Nov 21:15 (Ch4 runner):** Chapter 4 test + solutions built (`tools/test/ch4/build.py`, Mathspace Ch 3 topic assessment transformation Qs + Ch 3 review Q8–13, /39, Draft). **Chapter 4 queue finished**; Ch 4 runner turned off.
- **15 Nov 20:51 (Ch4 #5):** l14 (4C) slides (`lessons/4C slides.html/.pdf`, 20 slides) + worksheet (4 pp, student + solutions) built from `tools/deck/l14/`; Draft; copied to G: 01 Lesson materials; 11 ledger rows.
## 15 Nov 20:52 — Ch3 #6: Chapter 3 revision booklet (Draft)
Chapter 3 revision booklet + solutions built (`tools/revision/ch3/`, 16 pages each, Draft) from the Insight regression questions not used in Ch 2; transformation questions left for Ch 4. On G: and the Ch 3 check card. Note: that card's 'Chapter test' entry still points at the Ch2 test (task 7 will replace it).
## 15 Nov 21:00 — Ch5 #4: lesson l17 (5B moving means) built (Draft)
`tools/deck/l17/` (build.py, worksheet.py, figs.py) → `lessons/5B moving means slides` (20), `5B moving means worksheet` (+ solutions, 3 pages), copied to G: 01 Lesson materials. Exits swapped with l18 (centring item moved to l18); APK 2E #10 burnt → dropped; l18 still lists 2E #10 (replace it). CAS moving-means steps written (Draft). 5B video link still blank.

## 15 Nov 20:42 — Ch4 #4: lesson l13 (4B) built (Draft)
`tools/deck/l13/` (build.py, worksheet.py, figs.py) → `lessons/4B slides` (22), `4B worksheet` (+ solutions, 4 pages), copied to G: 01 Lesson materials. Do Now 2 swapped to VCAA 2024 NHT E1 Q9 (2026 E1 Q7 burnt by l09). Exit 2 = Edrolo 3E Q12a–b only (part c burnt by l09). Ex 4 points read off the Cambridge plot. 4B video links still blank.
## 15 Nov 20:45 · Ch3 #5: lesson l11 (3C) (Draft)
- `lessons/3C slides` (29, CFAT 1.3.1 slide first) + `3C worksheet` / `solutions` (6 pages), built by `tools/deck/l11/` (figs.py adds `ts()` line graphs and `resid()` residual plots); copied to G: 01 Lesson materials; planner card + ledger updated.
- For Rocco to check: YT-3B-8 (written), CAS steps for residuals / regression-analysis; 3B/3C videos still blank in videos.json.

## 15 Nov 20:23 — Ch4 #3: lesson l12 (4A) built (Draft)
`tools/deck/l12/` (build.py, worksheet.py, figs.py) → `lessons/4A slides`, `4A worksheet` (+ solutions), copied to G: 01 Lesson materials. Planner card has the materials; ledger rows added. No exits (card). See QUEUE Decisions log.

## 15 Nov 20:45 — Lesson l16 (5A) slides + worksheet (runner, task Ch5 #3)
- `lessons/5A slides.html/.pdf` (32 slides) and `5A worksheet(.pdf)` + solutions (6 pages), Draft, on the l16 card and on G:. Built by `tools/deck/l16/` (`figs.py` has `ts()`, a reusable time series plot with point/segment reveal, trend lines and marker lines: use it for l17–l22).
- APK swap: Cambridge U1&2 7B #3 was burnt in l05 → 7D #7. Plots redrawn with values read off the sources (approximate). Exit % from VCAA past reports.
## 15 Nov 20:18 — CFAT 1.5.1 + 1.5.2 (runner, task Ch5 #2)
- CFAT 1.5.1 (5A–5C) and CFAT 1.5.2 (5D–5E) built (`tools/cfat/ch5/`), Draft, HTML + PDF + solutions in `lessons/` and on G:. Planner l20/l22 cards updated; 19 Edrolo exercise Qs added to `tools/ledger_manual.csv`.
## 15 Nov 20:19 · Ch3 #4: lesson l10 (3B) (Draft)
- `lessons/3B slides` (27) + `3B worksheet` / `solutions` (5 pages), built by `tools/deck/l10/`; copied to G: 01 Lesson materials; planner card + ledger updated.
- Engine segmented-bar palette now 5 colours. Exit 1 = Edrolo's adapted wording of VCAA 2019 E2 Q5c. 3B videos still blank in videos.json.

## 15 Nov 20:01 — Lesson l09 (3A) slides + worksheet (runner, task Ch3 #3)
- `tools/deck/l09/build.py` (+ figs.py, shoot.py, worksheet.py; sources in docstrings) → `lessons/3A slides.html/.pdf` (26 slides, CFAT 1.2.3 slide first) and `lessons/3A worksheet(.pdf)` + solutions (4 pages). Copied to G: `01 Lesson materials`. Draft.
- Do Now 2026 NHT E1 Q11 replaced by 2026 E1 Q7 (see Decisions log). Ledger + planner card updated. 3A MaffsGuru video link still blank.

## 15 Nov 19:59 — Chapter 4 lesson cards l12–l15 prefilled (runner, task Ch4 #1)
- `tools/prefill_ch4.py` (sources in docstring) → `planner/unit-plan.json`. You trys: Ex 1 Edrolo 3D WE2, Ex 2 3E WE1a, Ex 3 3E WE1b, Ex 5 3E WE1c, Ex 6 3D WE4, Ex 7 3E WE1d; Ex 4 (log y) written: `planner/written-youtrys.json` YT-4B-4. Exits: l13 Edrolo 3E Q10, Q12a–b; l14 3E Q11; l15 3D Q14, 3E Q13; l12 none.
- Coursework by skill (Cambridge 4A–4D). CAS steps written for transformed-lsrl, transformation-check (Draft). 4A–4D videos added as `draft`. 31 planned rows in `tools/ledger_manual.csv`.
- For Rocco to check: CAS steps; YT-4B-4; l12 has no exits.
## 15 Nov 20:00 — Chapter 5 lesson cards l16–l22 prefilled (runner, task Ch5 #1)
- `tools/prefill_ch5.py` (sources in its docstring) → `planner/unit-plan.json`. Do Now: tags fixed to the index; replaced 2024 NHT E2 Q1aii (burnt) → 2026 E2 Q1b (l22), 2023 E2 Q4b (deseasonalising = l21's own content) → 2026 NHT E2 Q4bi (l21), 2025 E1 Q12 (Ch4 reserved it) → 2024 NHT E1 Q12 (l18).
- You trys: Edrolo 4A WE1–2, 4B WE1–3 (WE2 split a–b/c/d over Ex 9–11), 4C WE1–2, 4D WE1–5 (WE1 split: a → Ex 17, b → Ex 14), 4E WE1–2. Ex 2, 3, 5, 6 written (`planner/written-youtrys.json` YT-5A-2/3/5/6; Edrolo U1&2 has no time series). Spare: Edrolo 4D WE6.
- Coursework = Cambridge 5A–5E by skill (5B split Q1–5 / Q6–14; 5D split Q1–5, 13–15 / Q6–12, 16–17). CAS steps written for time-series-plot and trend-line (Draft); moving-means left for first use (l17). 5A–5E videos `draft`, links blank. 49 planned ledger rows.
- For Rocco to check: the four written You trys; CAS steps against the CAS guides.
## 15 Nov 19:45 — CFATs 1.3.1 and 1.3.2 (runner, task Ch3 #2)
- `tools/cfat/ch3/build.py` (content, sources in docstring) + `build_html.py` (copy of ch2 + tables/subscripts) + `crop.py` → `lessons/CFAT 1.3.1 (3A-3B)` and `CFAT 1.3.2 (3B-3C)` (.html/.pdf + solutions, 2 pages each, /15). On G: `01 Lesson materials`. Draft on the l11 (1.3.1) and l12 (1.3.2) cards, as already planned there.
- 1.3.1: Edrolo 3A Q1, Q2, Q6, 3B Q1, Q4 (MC); 3A Q3, Q8, 3B Q2, Q7. 1.3.2: 3A Q11, Q4, 3C Q3 (MC); 3C Q4, Q6, Q8a–c. 18 ledger rows.
- For Rocco to check: 1.3.2 has only 3 MC (Edrolo 3C has one non-burnt MC); 3C Q4b answer is Edrolo's 57.26/−3.26 (rounded equation gives 57.20/−3.20, noted in solutions); part marks set by Claude.
## 15 Nov 19:36 — Ch 2 test (runner)
- `lessons/Ch2 test(.html/.pdf)` + solutions: Mathspace Ch 2 topic assessment verbatim (8 MC + 12 SA, /41), CFAT layout, Draft; build `tools/test/ch2/build.py`; on G: `01 Lesson materials`; on the Ch 2 check card; Mathspace Q1–20 burnt in the ledger. **Chapter 2 queue finished**; Ch 2 runner turned off. Coursework check sheet on that card is still todo (not a queued task).
## 15 Nov 19:39 — Chapter 3 lesson cards l09–l11 prefilled (runner, task Ch3 #1)
- `tools/prefill_ch3.py` (sources in its docstring) → `planner/unit-plan.json`. Do Now: 6 burnt/duplicate or same-lesson picks replaced (see QUEUE Decisions log). You trys: Ex 1 Edrolo 3A WE3, Ex 3–4 Edrolo 3B WE1–2, Ex 6–7 Edrolo 3C WE2–3; Ex 2, 5, 8 written (`planner/written-youtrys.json` YT-3A-2, YT-3B-5, YT-3B-8). CAS You try l09 = Edrolo 3A WE1.
- Coursework = Cambridge 3A Q1–16, 3B Q1–7 (l10), 3B Q8–20 + 3C Q1–3 (l11), by skill. CAS steps written for lsrl, lsrl-predict, residuals, regression-analysis (Cambridge CAS 1/2, Draft). 3A–3C videos added as `draft` (links blank). 27 planned rows in the ledgers. CFAT 1.2.3 kept on l09.
- For Rocco to check: CAS steps against the CAS guides; the three written You trys.

## 15 Nov 19:30 — Chapter 2 revision booklet (runner, task Ch2 #9)
- `tools/revision/ch2/build.py` (questions `qdata.py`, figure crops `crop.py` → `crops/`, PDF `pdf.py`) → `lessons/Ch2-revision-booklet(.html/.pdf)` + `-solutions` (10 pages each). G: `01 Lesson materials\Ch2 revision booklet(.html/.pdf)`, `… solutions`. Draft on the Ch 2 check card.
- Insight GM1 MC Q1, 6, 33, 34 (2C), 28 (2D), 12, 24 (2G), 9 (2H), 17 (2I); GM2 Q13a (2B), Q1, 3, 6, 9 (2C), Q2a–b (2F), Q4b,d, Q5a,f,g, Q7a,c, Q14c (2G). Regression parts left for Ch 3. 2A/2E have no own section (see Decisions log).
- For Rocco to check: figures are scan crops (grey; GM1 Q1 says red/yellow); Q6/Q9 trial-exam table laid across the page.

## 15 Nov 19:20 — Lesson l08 (2I) slides + guided worksheet (runner, task Ch2 #8)
- `tools/deck/l08/build.py` → `lessons/2I slides.html/.pdf` (13 slides, PDF 17 pages; screenshots `tools/deck/l08/shoot.py`). `tools/deck/l08/worksheet.py` → `lessons/2I worksheet(.html/.pdf)` + `… worksheet solutions` (1 page each). Same names on G: `01 Lesson materials`. Draft on the l08 card.
- Do Now (card): VCAA 2023 E1 Q10 (59%), 2026 E1 Q5 (report not out), 2024 E2 Q3c (57%), 2024 NHT E2 Q2b (no %). Learn: Cambridge 2I p. 155 table + flowchart. No APK/examples/exits (card). LI/SC written for 12MAG (none printed).
- For Rocco to check: 2I MaffsGuru link still blank; worksheet is only the guideline table to complete.

## 15 Nov 19:15 — Lesson l07 (2G-2H) slides + guided worksheet (runner, task Ch2 #7)
- `tools/deck/l07/build.py` → `lessons/2G-2H slides.html/.pdf` (30 slides, PDF 49 pages; screenshots `tools/deck/l07/shoot.py`). `tools/deck/l07/worksheet.py` → `lessons/2G-2H worksheet(.html/.pdf)` + `… worksheet solutions` (4 pages each). Same names on G: `01 Lesson materials`. Draft on the l07 card.
- Do Now: VCAA 2025 E1 Q10 (63%) and 2024 E2 Q3d (78%) replace 2024 E1 Q9 (3A) and 2025 NHT E2 Q4g (2G) — see Decisions log; plus 2024 NHT E1 Q6, 2024 E2 Q1aii (77%). APK Cambridge U1&2 7C #6, VCAA 2019 E2 Q4a (84%). Examples 17–21 + Edrolo 3C WE1a/b, YT-2G-19/20/21; 2H You try Edrolo 2D WE2; exits VCAA 2017 E1 Q12 (81%), 2019 E2 Q4c (76%).
- For Rocco to check: Example 21 / YT-21 scatterplots generated (exact r); 2G MaffsGuru link still blank.

## 15 Nov 18:57 — Lesson l06 (2F) slides + guided worksheet (runner, task Ch2 #6)
- `tools/deck/l06/build.py` → `lessons/2F slides.html/.pdf` (20 slides incl. CFAT 1.2.2 timer slide, PDF 30 pages; screenshots `tools/deck/l06/shoot.py`). `tools/deck/l06/worksheet.py` → `lessons/2F worksheet(.html/.pdf)` + `… worksheet solutions` (3 pages each). Same names on G: `01 Lesson materials`. Draft on the l06 card.
- From the l06 card: Do Now VCAA 2025 NHT E1 Q9 (replaces 2024 E1 Q10, see Decisions log), 2024 E1 Q5 (80%), 2023 E2 Q3c (60%), 2024 NHT E2 Q1c (no %); APK Cambridge U1&2 7C #4, #5 (r = 0.657, moderate), VCAA 2016 E1 Q12 (67%, original wording); Example 16 + Edrolo 2D WE1; CAS slide (Cambridge CAS 2, r = 0.82); exit VCAA 2020 E2 Q6b (50%). Nothing else dropped.
- For Rocco to check: r-gallery plots are generated (exact r); VCAA scatterplots redrawn from read-off values; Learn 'classifying' table is small on screen.

## 15 Nov 18:43 — Lesson l05 (2D-2E) slides + guided worksheet (runner, task Ch2 #5)
- `tools/deck/l05/build.py` → `lessons/2D-2E slides.html/.pdf` (26 slides, PDF 41 pages; screenshots `tools/deck/l05/shoot.py`). `tools/deck/l05/worksheet.py` → `lessons/2D-2E worksheet(.html/.pdf)` + `… worksheet solutions` (4 pages each). Same names on G: `01 Lesson materials`. Draft on the l05 card.
- From the l05 card: Do Now VCAA 2025 NHT E1 Q11, Q5 (no %), 2025 E2 Q1d (89%), 2023 E2 Q1bii (39%); APK Cambridge U1&2 7B #3, VCAA 2020 E2 Q4bi (78%, original wording); Examples 13–15 + Edrolo U1&2 6B WE3, WE1, Edrolo 2C WE4; CAS slide (Cambridge CAS 1 data) + CAS You try Edrolo 2C WE3; exits VCAA 2018 E2 Q2b (90%), 2016 E2 Q3a (78%), original wording. Nothing dropped.
- New: `tools/deck/l05/figs.py` (scatterplot SVG with hideable trend line/curve, highlightable points) and a Direction · Form · Strength · Outliers answer template (`dfs()` in build.py).
- For Rocco to check: scatterplots redrawn (Example 15 and Edrolo 6B WE1/WE3 clouds approximate); 2E MaffsGuru link still blank.

## 15 Nov 18:22 — Lesson l04 (2C) slides + guided worksheet (runner, task Ch2 #4)
- `tools/deck/l04/build.py` → `lessons/2C slides.html/.pdf` (27 slides, PDF 45 pages; screenshots `tools/deck/l04/shoot.py`). `tools/deck/l04/worksheet.py` → `lessons/2C worksheet(.html/.pdf)` + `… worksheet solutions` (5 pages each). Same names on G: `01 Lesson materials`. Draft on the l04 card.
- From the l04 card: Do Now VCAA 2026 NHT E1 Q5 (no %), 2024 E1 Q6 (53%), 2023 E2 Q1ci (88%), Q2bi (87%); APK Cambridge U1&2 2I Now try this 27 (for checklist #16), VCAA 2019 E2 Q2aii (87%), 2021 E1 Q4 (60%, original wording); Examples 9–12 + Edrolo 2B WE2, WE1, WE3, WE4; exits VCAA 2016 E1 Q8 (45%), 2019 E2 Q3 (36% full marks), 2017 E2 Q2e (43% full marks). Nothing dropped.
- New: `tools/deck/l04/figs.py` (parallel boxplots with highlightable box/median/whiskers/outliers, parallel dot plots, back-to-back stem plots; slide + worksheet). Example reports are in SOCS order with a 'Conclude' line. Ledger: l04 rows 'used'; Example/You try rows added (not burnt).
- For Rocco to check: figures are redrawn (values read off the textbook/VCAA figures); 2C MaffsGuru video link still blank, so the videos slide is empty.

## 15 Nov 18:01 — CFAT 1.2.3 (2E–2H) added (live session)
- Rocco: Chapter 2 has THREE CFATs; 1.2.3 sits on the l09 (3A) card. Built with the others by `tools/cfat/ch2/build_html.py`: /15 (5 MC + 4 short answer), Edrolo 2D Q1, Q2, Q3, Q4, Q6, Q7, Q9 + 3C Q1, Q2 (2G r² questions live in Edrolo 3C). Student + solutions, 2 pages each; planner card + ledger updated. CFAT subtitles now show ranges with an en dash (2A–2B).

## 15 Nov 17:58 — Lesson l03 (2A-2B) slides + guided worksheet (live session, task Ch2 #3)
- `tools/deck/l03/build.py` → `lessons/2A-2B slides.html/.pdf` (35 slides, PDF 59 pages; screenshots `tools/deck/l03/shoot.py`). `tools/deck/l03/worksheet.py` → `lessons/2A-2B worksheet(.html/.pdf)` + `… worksheet solutions` (6 pages each). Same names on G: `01 Lesson materials`. All Draft on the l03 card (materials added; no bound reference: paused).
- Built only from the l03 card: Do Now VCAA 2024 E1 Q7 (82%), 2023 E1 Q5 (84%), 2024 E2 Q1ai (96%), Q1b (84%); APK Cambridge U1&2 2A #2, 1A #2; Examples 1–8 + the 8 mapped You trys; exits VCAA 2018 E2 Q1d (94%) and 2021 E1 Q3 (A 50%, distractor C 28%). % from the examiner reports on G:. Nothing dropped.
- New in the deck: a grouped bar chart (`gbar` in l03/build.py, for Edrolo 2A WE2) and a two-way table helper `tw()` (cells highlightable). Ledger: l03 rows now 'used'; 16 Example/You try rows (not burnt).
- Note for Rocco: You try 6 (Edrolo 2A WE2) is a grouped bar chart task, as mapped on the card, though Example 6 is about describing a 3 × 3 table.

## 15 Nov 17:27 — Ch 2 CFATs rebuilt (runner, task Ch2 #2)
- **15 Nov 20:04 (Ch4 runner):** CFAT 1.4.1 (4A-4B, /11: Edrolo 3D Q4, Q7, Q2; 3E Q1, Q6, Q7, Q2) on the l14 card and CFAT 1.4.2 (4C-4D, /16: Edrolo 3D Q10, Q1, Q3a-c; 3E Q5, Q3, Q8, Q4) on the l16 (5A) card. Built by `tools/cfat/ch4/build_html.py` (content `build.py`, figures `crop.py`); Draft; on G: in 01 Lesson materials; burnt in tools/ledger.csv.
- **Changed (Rocco, 15 Nov): CFATs are HTML + PDF, not Word.** Rebuilt as `lessons/CFAT 1.2.x (…).html/.pdf` (+ solutions) by `tools/cfat/ch2/build_html.py` in the CFAT 1.1.x layout, 2 pages each; Word files removed from the repo (Rocco deletes the .docx copies on G:). Original note: `lessons/CFAT 1.2.1 (2A-2B).docx/.pdf` (/17: 5 MC + 4 short answer) and `CFAT 1.2.2 (2C-2D).docx/.pdf` (/16: 5 MC + 3 short answer), each with a `solutions` copy (red answers + marks). Rule 8: Edrolo U3&4 exercise questions only. Built by `tools/cfat/ch2/build.py` (figures cropped by `crop.py`; sources in the docstring). Also on G: in 01 Lesson materials.
- Planner: both CFAT cards updated (questions, marks, Draft) + material entries with Student copy / Solutions. Ledger: old CFAT 1.2.1 rows set burnt = no (incl. VCAA 2017 E1 Q6 via Edrolo 2A Q12, now free); 17 new rows.
- Open questions Q1–Q6 logged in QUEUE Decisions log (Q5 decided: videos stay draft until each lesson task checks them).

## Start here (handoff, 15 Nov 23:05)
- **Last done:** Ch 1 test + solutions (draft, Rocco to check: see below). Planner UI: assessment cards (CFATs, chapter tests) no longer show the "Set in L# · covers …" line (it's in the details); Student copy / Solutions are two side-by-side cards (`.cp2`/`.cpc` in `planner/index.html`). Rocco: "much better".
- **Waiting on Rocco:** check Ch 1 test draft (figures print small; Q12 bar-chart solution drawn for 12MAG; Mathspace Q8 left out).
- **Next jobs:** CFAT 1.1.1–1.1.3 solutions copies; 1H–1I guided worksheet; bound reference entries (1G, 1H–1I); rebuild S2–S3 on the slide templates; see "Open / later" below.

## Done 15 Nov: Chapter 1 test (draft, Rocco to check)
- `lessons/Ch1 test.html/.pdf` + `Ch1 test solutions.html/.pdf` (5 pages each), build `tools/test/ch1/build.py` (Ch 2 layout). Also on G: `01 Lesson materials`. Planner card updated (status draft); `planner/tests.json` re-run.
- Source: Mathspace Ch 1 topic assessment + answer key, verbatim, /37 (19 Qs). Figures are crops of the Mathspace PDF.
- Left out: Mathspace Q8 (1.09 comparing two boxplots = Cambridge Ch 2). Adapted: Q12 bar chart solution drawn for 12MAG (key shows none). Short-answer solutions add one line of working above the key's answer.
- Ledger: 19 Mathspace Ch1 rows added to `tools/ledger_manual.csv` (burnt).

## Done 15 Nov (17:30, queue runner): Ch 2 task 1 — lesson cards l03–l08 prefilled (Draft)
- `tools/prefill_ch2.py` (sources in its docstring) → `planner/unit-plan.json`. Do Now: replaced burnt/duplicate picks (2023 E1 Q4, 2024 E1 Q1, 2025 E1 Q4, 2025 E2 Q1b, 2025 NHT E2 Q3a), the 4B-tagged 2025 NHT E1 Q10 and the same-lesson 2023 E2 Q3b; l08 got 4. Secs now follow vcaa_current_index.
- You trys mapped from Edrolo U3&4 2A–2D + 3C WE1 (r²); coursework = Cambridge 2A–2I Q ranges by skill + revision book. CAS steps written for scatterplot, correlation-r, r-and-r2 (from Cambridge CAS 1/2; marked Draft). Ch 2 MaffsGuru videos in videos.json (draft).
- Ledger: 46 planned rows added to `tools/ledger.csv` + new `tools/ledger_manual.csv`. Open questions in QUEUE.md.

## >>> NEXT JOB (start here): Lesson 2 (1C–1E) — slides, then worksheet <<<
**Lesson 1 is DONE apart from its bound reference:** slides READY (`lessons/S1-slides.html/.pdf`), guided worksheet READY (`lessons/S1-worksheet(-solutions).html/.pdf`, 5 pages; G: `1A-1B worksheet(.pdf)`, `1A-1B worksheet solutions(.pdf)`).
**Bound reference work is PAUSED** (Rocco, 15 Nov: he wants to rethink the bound reference before we work on it). Don't build or change any bound reference cards until he says how.

**Lesson 2 = planner card `gm12-u3-s2`, subchapters 1C, 1D, 1E.** Do it the way Lesson 1 was done: one resource at a time, show Rocco (screenshots + findings table) before changing things, mark Ready only when he says so.
1. **Slides:** `lessons/S2-slides.html` is the OLD layout with no build script. Rebuild on the templates: new `tools/deck/s2/build.py` modelled on `tools/deck/s1/build.py` (rules: CLAUDE.md "Slide templates"). Known fixes: 'Homework' → 'Coursework'; Do Now has 3 items, needs 4 (2 × Exam 1 + 2 × Exam 2, current-design VCAA from `tools/vcaa_current_index.csv`, not burnt in `tools/ledger.csv`); 2016 E1 Q3 tile '?%' → 87% (confirm in the examiner report). Check every item against its source PDF on G: (verbatim, citation, % from reports). Screenshots: `tools/deck/s1/shoot.py`; PDF: `tools/deck/pdf.py`. Log items in the ledger.
2. **Guided worksheet:** rewrite `tools/deck/s2/worksheet.py` on `tools/deck/ws2.py`, copying the shape of `tools/deck/s1/worksheet.py` (rules: CLAUDE.md "Guided worksheets"). The current S2 worksheet is the old wslib style: replace it, same file names (G: `1C-1E worksheet(.pdf)`, `1C-1E worksheet solutions(.pdf)`). Fewest pages without cramming (3 subchapters, roughly 6 pages).
3. Then review the Lesson 2 planner card (Do Now, APK, examples/you trys, exits, coursework match the slides).

## Done 15 Nov (16:40): Lesson 2 slides round 2 (Rocco's answers)
- Planner card is the basis: added APK VCAA 2016 E2 Q1d (adapted, Edrolo U1&2 1C Q17, 52%) and VCAA 2017 E2 Q2b (adapted, Edrolo U1&2 1C Q15, 87%). Both burnt in the ledger.
- CAS dot plot slide (TI-Nspire only; cas-skills.json dotplot `tiOnly`, planner hides the ClassPad card).
- SOCS: new `socs()` template in tpl.py, Learn slide 'Describing a distribution: SOCS' (replaces 'Centre, spread and outliers'), WE9 answer in SOCS. Rule in CLAUDE.md.
- 42 slides, PDF 68 pages, G: updated. Still Draft until Rocco reviews.

## Done 15 Nov (16:xx): Lesson 2 slides rebuilt on the templates
- `tools/deck/s2/build.py` → `lessons/S2-slides.html` (39 slides) + PDF (63 pages); G: `1C-1E slides.html/.pdf`. Screenshots `tools/deck/s2/shoot.py`. Sources + report %s in the build docstring (all checked against the PDFs on G:).
- Do Now now 4: + VCAA 2024 E1 Q1 (78%). % fixed: 2023 E2 Q1a 50%, Q2ai 95%; exits 93% / 87% / 71% with distractors. Exit questions use the original VCAA wording. 'Homework' → Coursework; Key ideas, check-in, videos slides added.
- Template additions: `data-show` + hidden dots (dot3 cfg `hid`) / leaves (class `hid0`) for building dot and stem plots step by step; bar/dot highlights (rect.hy …); TMPL 4th item = attrs for the turn-green click (e.g. data-stat); `.dlist` data grids; `table.t.cmp` compact tables.
- Ledger re-run (HANDOFF rows kept). Planner S2 Do Now updated.
- Next: Rocco's feedback on S2 slides → then S2 guided worksheet on ws2.py.

## Done 15 Nov (to 15:55): Lesson 1 guided worksheet — READY
- `tools/deck/s1/worksheet.py` on the new library `tools/deck/ws2.py` (CFAT / revision-booklet style). Many rounds of Rocco's feedback, all captured as rules in CLAUDE.md "Guided worksheets" (header + page numbers, split Example/You try boxes, scaffolded Examples vs blank You trys, CFAT dashed separators, VCAA source in box headers, no references/CAS/notes/guess boxes, coursework box with Due lines and signatures). Real sources are in the script's docstring.

## Done 15 Nov (13:10): bound reference cards 1C (full), 1D (half), 1E (half)
- `lessons/1C|1D|1E bound reference.html` + combined `1C-1E bound reference.html`; also on G: `01 Lesson materials`. Planner S2 card updated.
- New helpers in `tools/bref/cards.py`: `hist()` (any histogram, axes optional), `mini()` (shape thumbnails), `dots()`, `stem()` (stem plot table, styles in bref.css). Neck-size dot plot image: `tools/bref/vcaa2020e2_q2a.png`.
- VCAA boxes: 1D = 2020 E2 Q2a (93%), 2016 E1 Q3 (87%, from the exam-practice index; S2 slide still says ?%); 1E = 2019 E1 Q3 (71%). 1C has no VCAA question from the lesson, so it carries Examples 6–9 + a description checklist.

## Done 15 Nov (13:30): bound reference card 1F (full A4)
- `lessons/1F bound reference.html` (+ G:), planner S3 card updated. VCAA boxes: 2017 E2 Q1ai (87%, the S3 APK) and 2026 NHT E2 Q1b, d (the S3 exit; NHT = answers only). Exit 1 (Edrolo 1G Q11, adapted from VCAA 2020 E2 Q4aii) left off: the original VCAA wording wasn't to hand.

## Done 15 Nov (13:50): bound reference card 1G (full A4)
- `lessons/1G bound reference.html` (+ G:), planner S4 card updated. New helper `box()` (boxplot SVG with fences, 25% bands, outlier dots; `axis=False` for sketches). VCAA box: 2020 E2 Q2c (55%), answer boxplot drawn. Left off for space: 2021 E2 Q1e (heptathlon, needs the 15-row table) and the APK firefighter question (Edrolo-adapted from VCAA 2017 E1 Q2).

## Done 15 Nov (14:10): bound reference cards 1H (full) + 1I (half)
- `lessons/1H|1I bound reference.html` + combined `1H-1I bound reference.html` (+ G:), planner S5 card updated. New helper `ncurve()` (normal curve with section %, x and z rows, optional shading).
- 1H VCAA boxes: 2019 E2 Q2b (58%), 2021 E2 Q1c (78%). 1I = own-words definitions only (Interactive Textbook; no Study Design dot point, no examples): half card has spare room. Ask Rocco whether to keep 1I separate or merge into 1H.
- All Chapter 1 bound reference cards (1A–1I) are now done.

## Done 15 Nov (13:00–13:25): planner + CAS guide + videos
- Planner: materials with nested copies show no top-level Open/PDF; lesson shapes cleared ('To be filled in last'); bound reference always nested with Open + PDF per card; PDFs + 'Download PDF' button on every bound reference.
- `docs/TODO.md` = full creation + review list.
- Self-study videos `planner/videos.json` (Ch 1 = MaffsGuru 1A–1I + TI z-scores, all approved). CAS guide `planner/cas-skills.json` (one master list; planner: CAS guide → skill → ClassPad / TI-Nspire with steps + one main video + More videos). Ch 1 steps complete; ClassPad dot plot to confirm.

## Done 15 Nov (afternoon): everything Draft + guided worksheets for S2, S3, S5
- **Rocco: every made resource is now 'Draft' on the planner** (materials 'ready' → 'draft'; CFAT cards 'Ready…/Written' → 'Draft'). Nothing goes back to Ready until it passes the fine-tooth-comb review.
- New worksheets (student + solutions, html + pdf; G: names `1C-1E worksheet(.pdf)`, `… worksheet solutions(.pdf)`): `tools/deck/s2|s3|s5/worksheet.py`, shared helpers in `tools/deck/wslib.py` (copied from s4/worksheet.py, plus hist, ncurve, stemfill, table/fillrow, build → html + PDF). Planner cards have Student copy / Solutions copies (S1 has no solutions copy).
- Page counts (target 4 = 2 double-sided sheets): S2 6, S3 4, S5 5. S4 is 4 (solutions 5).
- Worksheets follow the S4 shape (no Do Now section; APK → Example/You try pairs → CAS → exits with "guess the %" → skills checklist → coursework).
- `ws.css` (shared with S4) gained: stem leaves left-aligned, `stemfill` frames, taller answer cells in tables.

- **Lesson shapes cleared (Rocco, 15 Nov):** the planner's right-hand 'Lesson shape' pane now says 'To be filled in last' for every lesson (`SHAPES_ON=false` in `planner/index.html`). Fill them in at the very end.

## Done 15 Nov (afternoon): Lesson 1 slides rebuilt on the templates (deep review, resource 1 of 4)
- `lessons/S1-slides.html` (28 slides), build `tools/deck/s1/build.py`, screenshots `tools/deck/s1/shoot.py`. G: `01 Lesson materials\1A-1B slides.html`. **No PDF** (as S4); `1A-1B slides.pdf` on G: is stale — Rocco to delete.
- **No Do Now in Lesson 1** (Rocco: first lesson of the year, nothing to retrieve).
- Fixed vs old deck: 1A You try was Edrolo 1A **Q11** (an exercise) → now Edrolo 1A WE1–3; old 1B Learn used invented data (40 students' travel) → removed; APK '?%' → 70% (2021 E1 Q1), 57% (2020 E1 Q10) with distractor %s from the reports; exit 3 '?%' → 76%; exit 1 81% (Edrolo) → **83%** (2019 E2 report: 83% scored 1); 'Homework' → Coursework; check-in, Key definitions/formulas and Videos slides added; CAS slide (stats-list set-up, Cambridge 1A survey data).
- Dropped: the old think-pair-share survey slide; APK Cambridge U1&2 2B #5 (needs the 2A #2 table) removed from the planner card.
- Ledger: 'Lesson handout' and 'Exam Q (1A)' rows freed (Rocco agreed; `build_ledger.py` now skips them); S1 rows re-logged.
- Note: `y12_edrolo_exam_practice.csv` 1A Q14 says 90 (avg 0.9); the report shows 83% scored the mark.

## Done 15 Nov (14:30): S1 slides round 2 (Rocco's slide-by-slide feedback)
- New template features (tpl.py/js/css): answer TEMPLATE cards (dark → filled → green), inline ANS cards, data-hi highlights, data-grow, data-pks stem fading, final click restores all, every command word highlighted (not in quotes), title subtext one line each, key ideas as two static cards, video row stretches. Rules added to CLAUDE.md. S4/S5 rebuilt with the templates (not re-reviewed).
- S1: pills name the VCAA source; tree with arrows; Learn 1B slides = original tally/morph/report designs (study-mode and climate data); WE2–WE5 + You trys use answer templates; ice-cream cone icons on WE2; coursework from the planner card (incl. Ch 1 revision booklet).

## Done 15 Nov (14:50): S1 slides round 3 — Rocco: "amazing"; slides DONE, move on
- Tree reveals branch by branch; CAS slides static (template); % frequency formula on the left in one row; chart axes hidden until the Axes step; coursework as tick boxes; rules in CLAUDE.md.
- **Rocco: S1 slides READY** (planner status ready). PDF made with the new `tools/deck/pdf.py` (44 pages): question slides = question frame + final frame, other slides final frame only.

## Done 15 Nov: Lesson 5 slides (1H–1I)
- `lessons/S5-slides.html` (34 slides), also `01 Lesson materials\1H-1I slides.html` on G:. Build: `tools/deck/s5/build.py` (screenshots: `tools/deck/s5/shoot.py`).
- Order: title → Today's lesson → **CFAT 1.1.2 slide (20-min timer)** → Key definitions/formulas → Do Now ×4 → APK ×2 → Learn/WE/You try (+ CAS after WE29) → Learn 1I → exits ×2 → check-in → coursework → videos.
- Do Now: VCAA 2025 E1 Q1 (75%), 2024 E1 Q4 (68%), 2025 E2 Q1ci (69%), Q1cii (47%). APK: Cambridge U1&2 2G #13; Edrolo U1&2 1G Q14 (VCAA 2020 E2 Q2bi, 40%). Exits: Edrolo U3&4 1H Q12 (VCAA 2019 E2 Q2b, 58%), 1I Q13 (VCAA 2021 E2 Q1c, 78%). WE 28–34; You trys Edrolo 1H WE1, WE2, WE3, 1I WE1, WE2, WE3 (WE33: none). All logged in the ledger; planner card updated.
- Dropped from the card's APK (already burnt): Cambridge U1&2 2F #12 (S3) and Edrolo U1&2 1G Q13 (= VCAA 2017 E2 Q1bi, burnt by CFAT 1.1.3 via Edrolo U3&4 1H Q13).
- **1I is Interactive-Textbook only**: its Learn slide is in own words (population, sample, random sample) and no 1I examples exist in print. Rocco to check it against Cambridge GO. A 1I success criterion was added ("I can explain the difference between a population and a sample.").
- Template changes (reusable): `norm()` normal-curve chart (tpl.js `drawNorm`: x/z axis rows, section %, frag shading/marks), `cfat()` CFAT slide, histogram `clab` centred labels; **bug fix in `assemble`** (template CSS was inserted at the wrong place when the deck title differed from the engine's).
- Normal-probability CAS videos (ClassPad Help 80/470/81) are on the planner card but not on the slides: GM uses the 68–95–99.7% rule, not normCdf.
- Next: 1H–1I guided worksheet, bound reference entries (1G, 1H–1I), Ch 1 test (L6).

## Planner conventions (15 Nov)
- Material with several versions → `copies: [{label, file, pdf}]` renders side-by-side cards (Student copy / Solutions). A copy with no file shows "To make".
- Card text minimal: one-line description, no subtext on copies (also in CLAUDE.md).
- Material links get `?v=<time>` so browsers always open the newest file. Always overwrite the same file names when iterating; never make new copies.
- A4 HTML must open as A4 pages: inline `a4view.js` + `paged.polyfill.min.js` (see `tools/revision/ch1/build.py`, which also shows a grey "Loading A4 pages…" screen while it lays out).

## Done this session (14 Nov evening)
1. **Insight is never burnt** (Rocco). 10 Insight rows removed from `tools/ledger.csv`; `build_ledger.py` skips Insight.
2. **Lesson 4 (1G) slides** — `lessons/S4-slides.html` (29 slides), also `01 Lesson materials\1G slides.html` on G:.
   - Do Now: VCAA 2023 E1 Q1, Q6; 2025 E2 Q1a, Q1b. APK: Cambridge U1&2 2H #14, #15; Edrolo U1&2 1F Q16 (VCAA 2017 E1 Q2). Exits: Edrolo U3&4 1E Q19 (VCAA 2020 E2 Q2c), Q20 (VCAA 2021 E2 Q1e). WE 22–27 with You trys Edrolo 1E WE4, WE5 (CAS), WE6, 1F WE5. All logged in the ledger; planner card updated (Do Now, success criteria, coursework, slide link).
   - No PDF (Rocco). `01 Lesson materials\1G slides.pdf` on G: is stale — Rocco to delete it.
3. **Slide templates** — `tools/deck/tpl/tpl.py` (+ `tpl.css`, `tpl.js`); engine `tools/deck/engine.html` (made by `tools/deck/make_engine.py` from the old S4 build `s4/build_v1.py` + `s4/extra.js` boxplot drawer). All rules are in CLAUDE.md ("Slide templates"). Key functions: `title, today, keys, qslide (fx/F/V/FR formulas, plist + parts, afig + build, mc/dis), learn (kcard), cas (yt videos), checkin, coursework, videos, assemble`.
4. **Command words** — highlighted yellow in the question + a tile top right ("FIND · the value, with working"). The Study Design has no command-word list; VCAA's separate Glossary of command terms does (vcaa.vic.edu.au; the page needs a browser approval; definitions not yet captured). Not yet done: tag every item in `vcaa_current_index.csv` with its command word.

## Done 15 Nov: Chapter 1 revision booklet
- `lessons/Ch1-revision-booklet.html/.pdf` + `-solutions` (also `01 Lesson materials\Ch1 revision booklet*.html/.pdf` on G:). Linked on the Ch 1 coursework check + test card.
- Insight GM1 Q1–36 + GM2 Q1–12 "Investigating data distributions", CFAT style, one section per subchapter 1A–1H (gradual homework). Multi-part questions go in the latest subchapter they need; shared Insight stems repeated in each box.
- Build: `tools/revision/ch1/build.py` (questions in `qdata.py`, figures pre-rendered TikZ SVGs in `figs.json`). Template for later chapters.
- Notes: GM2 Q6a keeps Insight's answer (3); GM2 Q2a Insight median 35 vs stem plot 36 (noted in solutions).
- Rocco to delete on G: `Ch1 revision booklet PRINT.pdf`, `... solutions PRINT.pdf`, `... LaTeX.zip`, `... build files.zip` (superseded).
- CFAT 1.1.1–1.1.3 cards now use Student copy / Solutions (solutions not made yet). CFAT 1.1.3 added to the Ch 1 check card.

## Open / later
- **Lessons 1–3 (S1–S3)** still use the old layout → rebuild on the templates (also fixes 'Homework' → 'Coursework', S2 Do Now count, S3 extra exit, S2 '?%' → 71%).
- Ch 1 test (L6) not made.
- Embedded YouTube cards (CAS slide) show "Error 153" when the file is opened from disk; check they play on GitHub Pages.
- Heptathlon exit (slide 26): fits, but the 15-row table text is small.
- Command-word tagging of the item index; download VCAA glossary definitions.
- Planner cards vs slides for S1/S2 (APK differences); 2027 term dates → `planner/years/2027.json`; point Rocco's dashboard at the planner files (needs his go-ahead).

## Working notes
- Screenshots: `python3 tools/deck/s4/shoot.py "<slide list>" "<slide:steps,…>"` (writes to /home/claude/w/shots; adjust paths in a new session). Needs playwright + /usr/bin/google-chrome.
- Sources staged from G: `02 Sources\Textbooks\...` (Cambridge U3&4 1G = pdf pp. 73–88; Edrolo U3&4 1E = pdf pp. 54–68, 1F WE5 = p. 78; Edrolo U1&2 1F Q16 = p. 63).
- 2024 E1/E2 and 2025 NHT papers are scans (OCR). 2023 NHT is old design.

## 16 Nov 2026 (late) — Ch 1 interactives, Do Now off the decks, merged Ch 1 deck
- Rocco: Do Now slides removed from the lesson decks (S2–S5; S1 had none) and from 'Today's lesson'. Do Now lists stay on the planner cards (a printed Do Now sheet like 10MA's `planner/donow.html` is an option).
- New interactive helpers from the 10MA deck: `tools/deck/tpl/ia.js` + `ia.css`, helpers in `tpl.py`, guide `tools/deck/tpl/IA.md`, demo `tools/deck/demo/build.py`. 10MA-style controls (double click / → = next slide, double ← = previous cleared, double Backspace = clear). Used in S1 (card sort), S2 (tally→histogram, shape slider, stem plots leaf by leaf, log slider), S3 (data tiles, quartile halves, skew slider), S4 (tiles five-number summary, fence + boxplot sliders), S5 (z sliders).
- Merged deck: `python3 tools/deck/ch1/merge.py --pdf` → `lessons/Ch1 slides.html/.pdf` (165 slides, 254 PDF pages). Edit list for Rocco: `lessons/Ch1 slides edit list.docx` (one row per slide). Next: apply Rocco's edits from that file, rebuild the lesson decks, re-run merge.py.

## 17 Nov 2026 — slides rebuilt in the 10MA house style
- New builder `tools/deck/z10/` (HOWTO.md, shell files, `s3_build.py`, `check.py`). S3 rebuilt from scratch → `lessons/S3-slides-v2.html` (36 slides); the old `lessons/S3-slides.html` is untouched.
- Agreed with Rocco: one question template, parts a/b/c asked + answered in the working box, green ✓ Answer box, Watch out box for short-answer exam questions only, MC = answer then % bars (no distractor box), no command-word chips, median by (n+1)/2th position then counting, thin centred line between two middle values, TI + ClassPad steps together, house-prices mean-or-median slider, one-tick check-in, 10MA coursework slide.
- Next: convert the other decks with this builder one lesson at a time (no Do Now or Videos slides: Rocco puts those on Google Classroom), PDF version, update planner links when a v2 deck replaces an old one.

## 17 Nov 2026 — slide standard + Chapter 1 decks replaced (branch slides-v2-ch1)
- **The slide standard is `tools/deck/z10/HOWTO.md`** (the only one; CLAUDE.md points to it). Library `tools/deck/z10/lib/` (`deck.py`, `core.css/js`, modules `num`, `cat`, `boxplot`, `normal`), starter `template_build.py`, `check.py`, `pdf.py`, `chapter.py`.
- Chapter 1 decks done: `s1_build.py` … `s5_build.py` → `lessons/S1-slides.html` … `S5-slides.html` (28, 39, 36, 26, 31 slides) + `S#-slides.pdf` (new `z10/pdf.py`: question slides 2 pages). The v2 files were renamed over the old decks; planner links unchanged.
  Refactor check: all five decks rebuilt on the library and compared with the approved v2 decks via `check.py` screenshots (every slide fully revealed): no differences (pixel diff), same check.py issue lists.
- `lessons/Ch1-slides.html/.pdf`: `python3 tools/deck/z10/chapter.py 1 S1 S2 S3 S4 S5`.
- Deleted (git history keeps them): old builders `tools/deck/s1..s5/build.py` + `shoot.py`, `tools/deck/ch1/merge.py`, the old merged `lessons/Ch1 slides.html/.pdf`. Worksheets (`tools/deck/s#/worksheet.py`) untouched; their docstrings still mention the old build.py (git history).
- `tools/deck/s4/build_v1.py` (used by `make_engine.py` to remake `tools/deck/engine.html` for the old `tpl.py` decks) read the OLD `lessons/S3-slides.html` as its template, so `make_engine.py` will no longer work as is; `engine.html` itself is unchanged. Only matters if the old template engine is ever remade.
- G: not updated from here: copy the new `S#-slides.html/.pdf` to `01 Lesson materials` as `1A-1B slides`, `1C-1E slides`, `1F slides`, `1G slides`, `1H-1I slides` (+ `Ch1 slides`).
- **Still to check against the source PDFs** (from the agents that built the decks):
  - S1: VCAA 2019 Exam 2 Q1a examiner report (% correct); chart images not checked against the books.
  - S2: Example 9 histogram heights sum to 1009 (check Cambridge p. 23); APK card mismatch for Cambridge U1&2 2C #6 and 9D #6.
  - S4: Example 24 outlier position 81 vs 86; APK 3 option %s; no You trys yet for Examples 24, 26 and 27.
  - S5: Example 28c is missing the word "how"; Example 30 lead-in sentence; exit % 58/78 vs 60/80 (check against the examiner reports).
- Next: convert the other decks to the standard (copy `template_build.py`), one lesson at a time.

## 17 Nov (later): Chapter 1 worksheets checked + Chapter 1 workbook
- All five Ch 1 worksheets (S1–S5) audited against the new decks and the worksheet standard and rebuilt: S1 5 pp, S2–S5 6 pp each (student = solutions). Fixes: question order/numbering matches the decks; missing questions added (S3 two VCAA 2024 Exam 1 MCs + two CAS examples; S4 Cambridge CAS 4); an invented lead-in removed (S5 Example 30); answers match the decks' ✓ Answers (all recomputed); 'Practice booklet' label (ws2.py default).
- New `tools/deck/chapter_workbook.py` → `lessons/Ch1-workbook.pdf` + `Ch1-workbook-solutions.pdf` (32 pp: cover + contents, lessons start on odd pages). On the planner under AoS 1 Unit resources.
- Still to check against the books: S5 Example 28c "Approximately many…" (missing "how"?); S2 Examples 7/9 small wording quirks ("a sample for 1000 babies"); S1 tables kept compact (no 'Frequency' super-heading, Exit 2 table turned) to stay at 5 pages.

## 17 Nov (afternoon): Chapter 1 workbook = the student booklet
- `tools/deck/chapter_workbook.py 1` → `lessons/Ch1-workbook.pdf` + solutions, 48 pp (12 A3 sheets in booklet mode): cover + contents, Ch 1 coursework check (`tools/coursework/ch1.py`, I check / Teacher check, Ch 1 review row), then S1–S5 workbook-edition worksheets with their Insight practice questions flowing on after the exits.
- Chapter 1 revision booklet removed from the planner (its questions are in the workbook). Ch 2 still uses its revision booklet + the Ch 1–2 coursework check until a Ch 2 workbook is built.
- Open: lesson worksheets' coursework boxes still say "Practice booklet · 1A section" (= the practice questions in the workbook); the Ch 1 test success-criteria table should move to the chapter test.

## 21 Nov 2026
- Rocco moved Step Up to `AOS 1\Chapter 1 [Step Up]` on G: and made the AoS folders the final home of all resources. Chapter 2 rebuilt to match Chapter 1:
  slides converted to z10 (S6–S11 + `lib/assoc.py`: two-way tables, grouped bars, scatterplots, back-to-back stem plots, parallel dot/box plots; Do Now and video slides dropped per the z10 rules);
  Ch 2 workbook (`chapter_workbook.py 2`, `tools/coursework/ch2.py`), practice = Insight + Cambridge skill sheets 2B, 2C, 2F (verbatim; sheet answer errors corrected and noted in qdata.py).
  Ch 2 revision booklet answers now sit inside their blanks (same page count both copies, as Ch 1). Wide Insight tables split into stacked chunks of ≤ 8 columns.

## 25 Nov 2026 (later): Ch 2 slides S7–S11 + workbook brought to the S6 standard
- Do Now slides for S7–S11 are now in code (`tools/deck/z10/ch2_dn.py`, figures in `dn/figs.json` from the 24 Nov G: decks): exam layout, options down the page, ask on its own line, formula first with colour-coded substitution, one step per line. NHT / 2026 items show "No % published".
- `lib/deck.py`: `AUTO_ASK` (S7–S11 on) puts the final ask of a question on its own line; MC without a % no longer needs OPTDIST.
- S7 Examples 9–12: SOCS report template shown first, filled line by line. S10 Examples 17–21: formula first, r² sentence template filled. S9 You try 16 moved after the CAS slide (as on G:).
- Workbook 2A–2B worksheet matches the S6 slides (APK 2 a–f, written You trys 1, 4, 6, Example/You try 2 parts b–c, Example 3 axes, You try sentences). Ch2 slides + workbook copied to AOS 1\Chapter 2 on G:.

## 25 Nov 2026 (evening): bound reference v2, Chapter 1
- New builder `tools/bref2/build.py ch1` (replaces tools/bref for Ch 1): each subchapter = our own summary box (key ideas, formulas, templates, diagrams drawn to match their data) + Cambridge yellow key-idea boxes + Cambridge worked examples, cropped verbatim from the PDF at 200 dpi (`tools/bref2/img/ch1/`), inside a 185 × 265 mm dashed cut-out on A4. No CAS (Rocco: CAS needs a rethink). Cards run 1–3 pages.
- Saved to G: `AOS 1\Chapter 1\Bound reference\` (1A–1I + `Ch1 bound reference (all).pdf`). Print at Actual size.

## 26 Nov 2026: bound reference v3, Chapter 1 (approved style)
- Builders: `tools/bref3/ch1.py` (styles, diagrams, fonts), `ch1_subs.py` (1A–1I pages), `ch1_cas.py` (CAS pages). One page per subchapter: our summary (content from Cambridge, Study Design, slide templates and the handwritten GenMathNotesFINAL notes now in 02 Sources\Bound references) + that subchapter's Cambridge worked examples; FORMULA boxes, TEMPLATE boxes (SOCS with the 26 Nov spread wording), grey tip boxes; AoS 1 blue; 185 × 265 mm cut-out.
- CAS pages: Cambridge CAS 1–4 boxes (1C histogram, 1E log histogram, 1F mean and sd, 1G boxplot), TI-Nspire and ClassPad versions.
- G: `AOS 1\Chapter 1 [Step Up]\Bound Reference\`: each subchapter PDF, each CAS PDF, and `Ch1 bound reference (TI-Nspire).pdf` / `(ClassPad).pdf` (13 pages: subchapters with their CAS pages slotted in). Supersedes tools/bref and tools/bref2.

## 10 Dec 2026: Study Design tags on the VCAA 2023–26 index
- New `sd` column in `tools/vcaa_current_index.csv`: every one of the 652 questions/parts tagged to one Study Design content dot point (DA-1.1 … NW-7.4). Script: `tools/vcaa_sd_tags.py`.
- Used by the "By Study Design" toggle on the Exam analysis tab of the 12MAG course files dashboard (Claude artifact; not on G: until Rocco says it's final).
- Never the main tag yet: DA-1.4, RF-5.2, NW-4.1, NW-5.2.
