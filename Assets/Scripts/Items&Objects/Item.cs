using UnityEngine;

[System.Serializable]
public abstract class Item : MonoBehaviour{
    public ItemDataSO data;

    public abstract void Use();
}

public class WeaponItem : Item {
    public override void Use() {
        WeaponItemDataSO weaponData = this.data as WeaponItemDataSO;
        Debug.Log("Used weapon : " + weaponData.name + "w/ damage : " + weaponData.damage);
    }
}

public class KeyItem : Item {
    public override void Use() {
        KeyItemDataSO keyData = this.data as KeyItemDataSO;
        Debug.Log("Used key with id : " + keyData.keyID);
    }
}

public class ConsumableItem : Item {
    public override void Use() {
        ConsumableItemDataSO consumableData = this.data as ConsumableItemDataSO;

        switch (consumableData.consumableType) {
            case ConsumableItemType.HealthPotion:
                Debug.Log("Used health potion");
                break;
            case ConsumableItemType.AttackPotion:
                Debug.Log("Used attack potion");
                break;
            case ConsumableItemType.SpeedPotion:
                Debug.Log("Used speed potion");
                break;
            case ConsumableItemType.Arrow:
                Debug.Log("Used arrow");
                break;
            case ConsumableItemType.Bomb:
                Debug.Log("Used bomb");
                break;
            default:
                Debug.LogWarning("Oggetto non trovato");
                break;
        }
    }
}



