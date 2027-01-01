# Brightfall

**A top-down 3D action-adventure by Lorenzo Mascia** · Unity 6 · C# · URP

I'm building Brightfall around the idea that a blocked path can become a shortcut home. In the first planned dungeon, you'll learn to lift boulders, use one to stop a charging Guardian, then move the rock you passed on the way in.

## Play the prototype

**Three hearts. Three sword hits to defeat your opponent.** In the current test arena, try blocking a head-on strike, then turn sideways. Both hits push you back. Only one costs you a heart.

Open the repository in Unity Hub with the editor version in [ProjectVersion.txt](ProjectSettings/ProjectVersion.txt). Open [SampleScene](Assets/Scenes/SampleScene.unity) and press **Play**.

| Move | Attack | Block | Jump | Pick up / drop |
| --- | --- | --- | --- | --- |
| WASD or arrows | Left click | Hold right click | Space | Tap E |

## How it works

- **[Melee combat](Assets/Scripts/General/Utils.cs)** — Both fighters check for hits 30% into a swing. A shared `Physics.OverlapSphere` query finds targets. Each `IDamageable` handles its own response.
- **[Directional defense](Assets/Scripts/Player/PlayerHealth.cs)** — The shield blocks strikes less than 50° off center. The player recoils through a Rigidbody impulse. [Enemies](Assets/Scripts/Enemy/Enemy.cs) use `NavMeshAgent.Move` for knockback so they stay on walkable ground.
- **[Interactions](Assets/Scripts/Player/PlayerInteract.cs)** — Carrying a crate disables attacks, blocking and jumping. Pickups enter the [inventory](Assets/Scripts/Items%26Objects/Inventory.cs), which uses ScriptableObject references to stack consumables and prevent duplicate weapons and keys.

## Roadmap · The Ancient Forest

- [ ] Add checkpoint respawns and Play Mode tests for blocks just inside, at and beyond 50°.
- [ ] Make potions restore one heart. Keep the potion if health is already full.
- [ ] Build a room where a crate holds down a pressure plate to reveal a key.
- [ ] Connect the forest to the sanctuary. Preserve inventory, opened doors and collected items across scene changes.
- [ ] Add the Strength ability, the Guardian encounter and the shortcut home. Save progress between sessions.
