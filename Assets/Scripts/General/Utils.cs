using Unity.VisualScripting;
using UnityEngine;

public static class Utils {

    // Metodo usato per convertire da input continuo a 8 direzioni
    public static Vector2 GetQuantizedDirection(Vector2 movement) {
        // Nessun input
        if (movement.sqrMagnitude < 0.05f)
            return Vector2.zero;

        // Lista delle 8 direzioni cardinali
        Vector2[] dirs = new Vector2[]
        {
        new Vector2(0, 1),     // N
        new Vector2(1, 1),     // NE
        new Vector2(1, 0),     // E
        new Vector2(1, -1),    // SE
        new Vector2(0, -1),    // S
        new Vector2(-1, -1),   // SW
        new Vector2(-1, 0),    // W
        new Vector2(-1, 1)     // NW
        };

        // Normalizza input
        Vector2 input = movement.normalized;

        // Trova direzione più vicina
        float bestDot = -999f;
        Vector2 bestDir = Vector2.zero;

        // Per ogni direzione tra le 8, vedo quella il cui prodotto scalare con la direzione attuale e' piu' grande
        foreach (Vector2 d in dirs) {
            float dot = Vector2.Dot(input, d.normalized); // Prodotto scalare
            if (dot > bestDot) { // Maggiore e' il prodotto scalare piu' sono vicini (infatti ortogonali se a 90 gradi, dove fa 0)
                bestDot = dot;
                bestDir = d;
            }
        }
        return bestDir.normalized; // Ritorna direzione
    }

    public static void AttackHitBox(GameObject attacker, float hitBoxRadius, Transform hitBoxOrigin, float attackDamage) {
        if (hitBoxOrigin == null) return;

        Collider[] hitInfoColliders = Physics.OverlapSphere(hitBoxOrigin.position, hitBoxRadius);
        foreach (Collider entityCollider in hitInfoColliders) {
            GameObject entity = entityCollider.gameObject;

            if (entity.transform.gameObject == attacker) continue;

            if (entity.transform.TryGetComponent<IDamageable>(out IDamageable entityDamageable)) {
                Vector3 attackDirection = (entity.transform.position - attacker.transform.position).normalized;
                entityDamageable.TakeDamage(attackDamage, attackDirection);
            }
        }
    }

    public static void DisableCollision(Collider cl1, Collider cl2) {
        Physics.IgnoreCollision(cl1, cl2, true);
    }

    public static void EnableCollision(Collider cl1, Collider cl2) {
        Physics.IgnoreCollision(cl1, cl2, false);
    }

    public static Item CreateItem(ItemDataSO data) {
        switch (data.itemType) {
            case ItemType.Weapon:
                WeaponItem newWeapon = new WeaponItem();
                newWeapon.data = data;

                return newWeapon;
            case ItemType.Consumable:
                ConsumableItem newConsumable = new ConsumableItem();
                newConsumable.data = data;

                return newConsumable;
            case ItemType.Main:
                KeyItem newKey = new KeyItem();
                newKey.data = data;

                return newKey;
            default:
                return null;
        }
    }
}
