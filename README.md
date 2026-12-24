# Frostlands test pack

Everything you need to join Si's Frostlands **test server**: Minecraft Java **26.3** on **Fabric loader 0.19.5**, with
the same 38 mods Si plays with (the Hearth Adventure pack). The server address is **not** in this repo; Si sends it to you
directly. You also have to be on the server's whitelist: send Si your Minecraft username.

## For friends (the short version)

1. Install the Fabric loader for Minecraft 26.3 (Fabric installer from https://fabricmc.net/use/installer/ → Client →
   Minecraft 26.3, loader 0.19.5). It adds a "fabric-loader-0.19.5-26.3" profile to the Minecraft Launcher.
2. In the Minecraft Launcher, edit that profile and give it its own **game directory** (for example a folder called
   `frostlands`), so these mods stay apart from your other worlds.
3. Put the 38 mods in that folder's `mods` subfolder: run `python3 install_mods.py "<that folder>/mods"`. It downloads
   each mod from Modrinth (or this repo's release) and checks every file.
4. Optional, for the look Si plays with: the Hearth shader from
   https://github.com/abizarresid/Frostlands-Minecraft/releases (Hearth.zip into `shaderpacks`, then pick it in
   Options → Video Settings → Shader Packs; Iris is already in the mod list).
5. Launch the profile, Multiplayer → Add Server → the address Si gave you.

## For AI agents (exact steps)

You are setting up a Minecraft Java client so its user can join a Fabric 26.3 server. Do this:

1. **Check Minecraft:** the official Minecraft Launcher must be installed and signed in (the user does the sign-in;
   never handle their password). Minecraft 26.3 needs Java 25+; the launcher's bundled runtime provides it.
2. **Fabric loader 0.19.5 for 26.3:** download the Fabric installer from https://fabricmc.net/use/installer/ (ask the
   user before downloading), then run it in client mode, for example
   `java -jar fabric-installer.jar client -mcversion 26.3 -loader 0.19.5 -dir "<.minecraft folder>"`.
   This creates the launcher profile `fabric-loader-0.19.5-26.3`.
3. **A separate game directory:** create a folder (e.g. `<.minecraft>/profiles/frostlands`). Set the profile's
   `gameDir` to it in `launcher_profiles.json`, or tell the user to set "Game directory" in the launcher's profile
   editor. Back up `launcher_profiles.json` first.
4. **Mods:** run `python3 install_mods.py "<gameDir>/mods"` from this repo. It reads `mods.json`: 38 mods come from
   Modrinth's CDN, 2 from this repo's releases (`hearth-christmas-1.0.0.jar` from v15.10.1, Si's own mod, which the server needs
   on the client; `ships-n-waves-0.1.0.jar` from v8, MIT licensed, by fluidhypr). Every file is checked against its SHA-1;
   if any reports MISMATCH, stop and tell the user. **All 40 are needed**: the server adds its own blocks and items,
   and a missing or different `hearth-christmas` jar will get you disconnected with a registry error.
5. **Memory:** the pack wants at least 4 GB. In the launcher profile's JVM arguments, set `-Xmx4G` (or 6G if the
   computer has 16 GB or more).
6. **Optional shader:** Hearth.zip from https://github.com/abizarresid/Frostlands-Minecraft/releases into
   `<gameDir>/shaderpacks`.
7. **Join:** the user launches the `fabric-loader-0.19.5-26.3` profile; Multiplayer → Add Server → the address Si
   gave them (it is a playit.gg address such as `something.tun.ply.gg`, no port needed).

**Updating:** when Si says the mod changed, pull this repo and re-run `install_mods.py` with the same folder. It
replaces only the files whose SHA-1 changed (latest: `hearth-christmas-1.0.0.jar` from release v15.10.1).

**If it goes wrong**

- **"You are not white-listed":** Si has to add the exact username.
- **"Mismatched mod" or registry errors:** re-run `install_mods.py`; the `hearth-christmas` jar must be the one from
  this release.
- **Can't connect:** the server only runs while Si's computer is on and hosting. Ask Si.

## What's in here

- `mods.json`: every mod's file name, SHA-1 and download URL.
- `install_mods.py`: downloads and verifies them (Python 3, standard library only).
- Release `v15.2` (2026-12-19: a bigger ferry with a long salon and benches you can sit on under way, a quicker crew under lag, the ferry follows smooth curves and comes in to new landings at Fair Harbour, Ashenhafen, Sa and Arj; minecarts run 2.5x faster on straights; fixes for overboard braces, false man-overboard below deck, Wind's double jump on deck, Campfire Aura and Ember Bolt on ships, and passengers stranded after a server restart.)
- Release `v15.1` (2026-12-18: the island ferry overhaul: a new steamer with a real crew you can see and talk to (captain, mate, sail hand and stoker, plus a line hand, engineer and cook on upgraded ports), who walk the decks, take turns at the wheel, reef the sails, stoke the boiler and pump the bilge; new landing stages at all nine stops; lanterns light the deck at night; ropes and sails turn with the ship.)
- Release `v15.0` (2026-12-15: sit on stairs, slabs, carpet and ledge edges with an empty hand (sneak to stand); a stair with a high back and armrests is a throne, and anyone who sneaks facing it kneels; snow settles like real snow, more up high and on shaded slopes with soft ragged edges instead of squares; dying in the Castle Ashenfels trap pits keeps your items. Use the Hearth shader v1.8.5: Light Rays, readable candle-lit rooms, waterfalls that look like falling water, a simpler settings menu.)
- Release `v14.9` (2026-12-14: sleds pulled by 2-4 tamed wolves or a reindeer (reindeer herds roam the cold mainland; tame with carrots), fast on snow and ice; snow bandits in their own white furs who arrive where you can see them (out of the drifts, from the trees, or on horseback), flank, warn before a purse grab, lose their nerve and always end, with far less chat; cargo marks its village at the top of the screen and rides on your back; shopkeepers live their day and sleep at night, tidier villages with no wild animals; Fair Harbour safe from mobs, boat stands at the landings, a Tailwind Charm for +15% boat speed; staffs and charms repairable on an anvil; proper Shipwright and shipping-desk screens. Use the Hearth shader v1.8.4: waterfalls join pools with foam and stepped streams flow as one current.)
- Release `v14.8` (2026-12-13: proper screens for villagers, shops, bounties and the fence, and a Journal on J; real numbers on gear tooltips (switch in the Journal); home-island creatures: tame a salamander or an otter, and raids by cinder imps or brine crawlers that go for a chest (catch the thief to get it back); snow bandits that ambush anywhere on the roads by day, warn you first, surrender, and camp under smoke you can see from far off; travellers, pedlars and bridge tolls on the roads; the Skin Walker talks like your friends; more headroom on the Water island's station stairs. Nothing breaks blocks.)
- Release `v14.7` (2026-12-12: home-island visitors: while you're on your own island, about once an hour something turns up: a trader's ship ties up at your dock for 10 minutes selling other islands' goods for Jingle Coins, a pod of whales off the coast, a falling star at night with loot where it lands, or a message in a bottle on the beach pointing to a cache. Nothing ever breaks blocks. Includes v14.6's zoom and steering camera.)
- Release `v14.6` (2026-12-11: client side only, the server is unchanged: Zoomify for zooming (hold C by default; scroll to zoom further) with Fabric Language Kotlin, which it needs; the third-person camera stands further back when you take a ship's wheel or drive a boat.)
- Release `v14.5` (2026-12-11: village life: bounty boards, innkeepers with beds, rumours and cargo jobs, village jobs and shops, smuggler fences, map pins for every village; snow bandits on overland cargo runs; ship crew jobs (bilge pump, sail winch and halyard, helm, galley stove, crow's nest, leaks and rails to mend) that pay coins and XP; whales; climb back aboard from the water or throw a lead; ships list when people crowd one rail; real screens for the Shipwright, shipping desk and crates; roads in new land get stairs on every step; storm swells capped at 18 blocks; no more water effect in undersea air pockets. Use the Hearth shader v1.8.2: light pillars and ground snow removed.)
- Release `v14.4` (2026-12-11: ships and the storm sea: no more sea drawn inside a ship's hull, ships climb each wave bow-up and pitch down the back instead of ploughing in, you swim where the drawn waves are (no swimming in air in a trough), peaked crests back on, storm surf runs a few blocks up beaches and throws spray at cliffs (needs the Hearth shader v1.8.1). Village safety: in or near every village, harbour, dock and home island the only hostile mob is the pillager; raids bring no witches.)
- Release `v14.3` (2026-12-11: storm seas: in a thunderstorm the sea runs in two crossing wave trains with steeper, peaked crests (peaks need the Hearth shader v1.8), spray tears off the crests and past your face, rain instead of snow at sea, distant lightning around ships, wind, sea roar and hull creaks; calm weather unchanged; plus everything in v14.2)
- Release `v14.2` (2026-12-10: smugglers come alive: the Black Gull hunts ferries on the long crossings (beat off her boarders for coins and a Smuggler's Chart), the six smugglers' caves have guards inside and a locked storeroom prize, pirate bounties on the bounty boards count toward the sanctum gates, fences sell Smuggler's Charts and drop rumours; the Skin Walker no longer vanishes when it transforms in daylight; knockback, dashes and grabs now actually move the player on their own screen; plus everything in v14.1)
- Release `v14.1` (2026-12-10: storms at sea: in a thunderstorm's giant swells ships heave up and down and roll and pitch harder, the deck slides you downhill when she tilts (sneak to brace), she slams into troughs, and green water sweeps across the deck and shoves you; calm weather is unchanged and nothing does damage; the Skin Walker, when you're alone, fakes your friend logging in and saying hi; plus everything in v14)
- Release `v14` (2026-12-10: the ferry sails into each harbour, ties up at the quay and lays a gangway, so you walk ashore and walk aboard instead of being teleported; the Ice Dragon fight reworked: it switches between players, leaves openings after its breath and dives, its hide cracks as it weakens, every hit shows and it shatters when it dies; the Skin Walker acts like the friend it copies and attacks after the reveal; shark bites get through netherite; creepers no longer break blocks; plus everything in v13)
- Release `v13` (2026-12-08: armour chestplates and the Christmas sweater now have elbow-length sleeves like vanilla diamond; Fair Harbour is a safe town where hostile mobs (including drowned from the sea) no longer spawn inside its walls; plus everything in v12)
- Release `v12` (2026-12-07: the Frost Serpent hits ships like an iceberg: ships tilt, slide, lose railings and sink in stages, and its animation no longer lags; cannons matter more: crew loading, an aim guide, new chain shot and frostbreaker shells, bonus damage when cannons and harpoons work together, and a bounty; armour pieces no longer show through each other; the Skin Walker watches from plain sight 25-35 blocks away, moves naturally and is one creature per run; plus everything in v11)
- Release `v11` (2026-12-07: Krampoon varieties, from weak to terrifying: Kramplings in packs, Coal-slingers that throw soot, Sack Brutes that grab and carry you off, Chainwraiths that fade in and out in storms, and the rare Krampus Warlord (new drops: Wraith Shackle, Warlord's Toll); the Frost Serpent reworked: swims and surfaces like a real sea creature, three phases, telegraphed attacks including frost breath and a rowboat squeeze, takes more damage above water, fair harpoon and cannon rules; the Skin Walker; Santa-suit Yuleforged armour and restyled tier gear; gear tooltips with real numbers; sanctum puzzles keep their progress across restarts; boss bars no longer linger; skins fixed; per-sanctum element unlocks; plus everything in v9)
- Release `v9` (2026-12-04: the last four sanctums, each with its own boss: the Earth Sanctum (the Rootvault, the Mossbound Colossus), the Water Sanctum (the Tidehold, the Tide Sovereign), the Wind Sanctum (the Galespire, the Tempest Roc) and the Ice Sanctum (the Frostcrown, the Ice Dragon), unlocked in order; weapon and bow balance fixes and no more friendly fire; plus everything in v8)
- Release `v8` (2026-12-03: six elemental bows (Emberstring, Tidebreaker, Rimefang, Rootsnare, Galewhisper, Stormcaller) and special arrows (seeker, splitting, grapple, starfall, vortex, blink); sharks and the Frost Serpent reworked to act like vanilla mobs, and the serpent no longer swims through ships; plus everything in v7)
- Release `v7` (2026-12-02: redesigned sanctums (one short path, no outside mobs, new fantasy exteriors), bosses that chase you with 5-6 telegraphed attacks, much stronger gear tiers and named weapons; plus everything in v6)
