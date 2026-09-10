using UnityEngine;

[CreateAssetMenu(fileName = "ItemData", menuName = "Scriptable Objects/ItemData")]
public class ItemDataSO : ScriptableObject {
    public string itemName;
    public string description;
    public Sprite icon;
    public ItemType itemType;

    public Transform prefab; // prefab dell'oggetto (per ora lo metto a tutti, e' utile per spawnarlo 
    // quando lo si usa dall'inventario)
}

public enum ItemType {
    Empty,
    Weapon,
    Shield,
    Consumable,
    Main, // non consumabile
}

// ScriptableObject specifici per gli oggetti

// Consumable items per ora cosi, tramite enum, se ne faccio molti meglio un altro sistema
public class ConsumableItemDataSO : ItemDataSO {
    public ConsumableItemType consumableType; // Tipo di consumable item
    // campi generici, per alcuni ci sono per altri no -> tipo durata e value magari per le pozioni, per bomb solo value
    // e corrisponde al danno
    public float value;
    public float duration;
}

public enum ConsumableItemType {
    HealthPotion,
    AttackPotion,
    SpeedPotion,
    Arrow,
    Bomb
}

public class WeaponItemDataSO : ItemDataSO {
    public float damage;
    public float range;
}

// Oggetti main (di "missione")
public class KeyItemDataSO : ItemDataSO {
    public int keyID; // identificativo per riconoscere la chiave
}
