# Settings guide. Singing Lessons Trainer

The full list of user-visible settings, with the bundled default and the meaning of each field, is now in the user guide, section 5: [`user_guide_ch_en.md`](user_guide_ch_en.md).

A few points that are easy to misread:

- Defaults come from the bundled `settings.ini`. The Advanced switch is not stored in the file.
- Qt writes the General group as `[%General]`. The tonal-error exponent key is `tonalErrorPower`, and the bundled value is `3`.
- The bundle turns on Play & Listen, auto-stop, and autocalibration. Theme is System, language is `en`, primary color is Stainless Steel, and font size is Normal (1.3).
- Use Only N is off in the bundle. DTW Distance Limit is 0 in the bundle, so the limit is off.

If a key is removed from the file, the program substitutes a fallback from the code. For some keys that fallback is different. Section 5 of the user guide has the details.
