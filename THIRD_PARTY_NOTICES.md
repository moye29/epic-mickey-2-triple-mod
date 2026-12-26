# Third-party notices

This package combines three upstream fan projects. It contains no
Disney game files: the game's exe and pak files are never included;
the HUD patch ships only the two changed members and rebuilds the
pak from the player's own copy, and the InputMappings change ships
as a VCDIFF delta.

- Chinese localization — newbility
  https://github.com/newbility/Disney_Epic_Mickey_2_CN
  Translation text: CC BY-NC-SA 4.0. Font: Source Han Sans SC
  (SIL Open Font License 1.1). The merged hud.gfx member in
  patches/member75_stored.bin contains this font and translation
  text, so that member is distributed under CC BY-NC-SA 4.0.

- 60 FPS unlock — Roskud (MIT)
  https://github.com/Roskud/epic-mickey-2-60fps-unlock
  Not redistributed here; users install it from the upstream repo.
  This package's co-op DLL is pointed at the SHA-256 of its DEM2.exe.

- Local co-op — Playforward / em2coop (MIT)
  https://github.com/Playforward/em2coop
  binkw32.dll here is their prebuilt proxy DLL with exactly one
  change: the embedded expected DEM2.exe SHA-256 string was replaced
  with the 60 FPS build's hash, so co-op stays enabled alongside the
  frame-rate unlock. tools/apply_vcdiff.py and
  patches/InputMappings.xml.vcdiff are from that project.
  Full MIT text: LICENSE-em2coop-MIT.txt.

Unofficial fan patch. Not affiliated with Disney. A legitimate copy
of the game is required.
