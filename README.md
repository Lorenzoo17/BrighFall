# Brightfall

**A top-down 3D action-adventure by Lorenzo Mascia** · Unity 6 · C# · URP · AI Navigation

At the entrance to the Ancient Forest, a boulder forces you to take the long way around. Deep in the dungeon, you learn to lift one and use it to stop a charging Guardian. On the way home, that first boulder looks like a shortcut.

That's the first expedition I'm designing for Brightfall. My goal is to make each new ability useful in a puzzle, in combat, and somewhere the player has already been.

**Current state** · One playable test arena. The first dungeon and the five-portal sanctuary are on the roadmap.

## Play the prototype

**Three hearts. Three sword hits to defeat your opponent.** Try blocking a head-on strike, then turn sideways. Both hits push you back. Only one costs you a heart.

Open the repository in Unity Hub with the editor version in [ProjectVersion.txt](ProjectSettings/ProjectVersion.txt). Open [SampleScene](Assets/Scenes/SampleScene.unity) and press **Play**.

| Input | Move | Attack | Block | Jump | Pick up / drop |
| --- | --- | --- | --- | --- | --- |
| Keyboard & mouse | WASD or arrows | Left click | Hold right click | Space | Tap E |
| Xbox controller | Left stick | X | Hold LT | A | Tap Y |

## Inside the prototype

**[Combat timing](Assets/Scripts/Player/PlayerCombat.cs).** Both fighters run a [shared hit check](Assets/Scripts/General/Utils.cs) 30% into a swing. One `Physics.OverlapSphere` query keeps short attacks easy to tune, but misses targets that enter the arc later. For slower swings, I plan to test a longer hit window with a one-hit-per-target rule.

**[Directional defense](Assets/Scripts/Player/PlayerHealth.cs).** Eight-way movement sets the shield's facing. A strike 45° off center is blocked. At 50° it gets through. The player recoils through a Rigidbody impulse, while [enemies](Assets/Scripts/Enemy/Enemy.cs) pause pursuit and use `NavMeshAgent.Move` for knockback.

**[Interactions](Assets/Scripts/Player/PlayerInteract.cs).** One action targets the nearest interactable object. Carrying a crate disables attacks, blocking and jumping. The [inventory](Assets/Scripts/Items%26Objects/Inventory.cs) uses ScriptableObject references to stack consumables and keep weapons and keys unique.

## Roadmap · The first expedition

### 01 · Survive the arena

- [ ] Add checkpoints so players can lose a duel, respawn and try again without restarting the scene.
- [ ] Cover the shield boundary with Play Mode tests at 49°, 50° and 51°.
- [ ] Connect healing to the heart display. A potion should stay in the inventory if health is full.

### 02 · Open the forest gate

- [ ] Connect the sanctuary and forest through a two-way portal. Preserve opened doors and collected items across scene changes.
- [ ] Build a gate that closes when the player steps off a pressure plate. Leaving a crate on it frees the player to reach the key.

### 03 · Turn the dungeon against its Guardian

- [ ] Use the key to reach the **Strength** upgrade. Extend the crate mechanic so players can now lift boulders.
- [ ] Give the Guardian a visible wind-up, a straight charge and a stun state. Lure it into a boulder to earn a brief opening.

### 04 · Find the way home

- [ ] Let players clear the original shortcut, bring a light fragment back to the sanctuary and light the first obelisk.
- [ ] Save the world state. After a restart, the obelisk should still glow and the shortcut should remain open.

> **First playtest question** — Will players remember the boulder and find their way back without a quest marker?

## Beyond the forest

| Planned destination | Gameplay concept |
| --- | --- |
| Shadow Cemetery | Shine the light orb on gravestones to reveal the order in which to open the crypts. |
| Pirate Island | Grapple between shipwrecks and discover a shortcut back to the docks. |
| Ruined Castle | Blast through cracked walls and angle the shield to cross exposed corridors. |
| Crystal Dungeon | Reveal hidden grapple points with the light orb to escape the final boss's attacks. |
