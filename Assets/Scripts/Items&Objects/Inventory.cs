using System.Collections.Generic;
using UnityEngine;

public class Inventory : MonoBehaviour {
    // faccio mappe/liste separate per poter fare sezioni di UI diverse piu' facilmente

    // Mappa per oggetti consumabili (oggetto, occorrenza (numero in inventario))
    [SerializeField] private Dictionary<ItemDataSO, int> consumableItemList;

    [SerializeField] private List<ItemDataSO> weaponItemList;
    [SerializeField] private List<ItemDataSO> mainItemList; // lista perche sono univoci

    public static Inventory Instance; // per ora singleton da qui, ma volendo si puo' non fare Monobehaviour e si puo'
    // mettere nello script del player!

    // get and set
    public Dictionary<ItemDataSO, int> GetConsumableItemList() => consumableItemList;
    public List<ItemDataSO> GetWeaponItemList() => weaponItemList;
    public List<ItemDataSO> GetMainItemList() => mainItemList;

    private void Awake() {
        consumableItemList = new Dictionary<ItemDataSO, int>();
        weaponItemList = new List<ItemDataSO>();
        mainItemList = new List<ItemDataSO>(); 

        // per evitare duplicati del singleton
        if(Instance == null) {
            Instance = this;
            return;
        }

        Destroy(this.gameObject);
    }

    public void AddItem(ItemDataSO itemToAdd, int amount = 1) { // Prendo ItemDataSO
        switch (itemToAdd.itemType) {
            case ItemType.Weapon:
                if (!weaponItemList.Contains(itemToAdd)) { // armi non stackabili (sono tutte diverse)
                    weaponItemList.Add(itemToAdd);
                }
                break;
            case ItemType.Consumable:
                if (!consumableItemList.TryAdd(itemToAdd, amount)) { // se fallisce (vuol dire che oggetto e' gia' presente)
                    consumableItemList[itemToAdd] += amount;
                }
                break;
            case ItemType.Main:
                if (!mainItemList.Contains(itemToAdd)) {
                    mainItemList.Add(itemToAdd);
                }
                else {
                    Debug.Log("Non posso avere main item duplicati");
                }
                break;
            default:
                break;
        }
    }

    public void RemoveItem(ItemDataSO itemToRemove, int amount = 1) {
        switch (itemToRemove.itemType) {
            case ItemType.Weapon:
                weaponItemList.Remove(itemToRemove);
                break;

            case ItemType.Consumable:
                if (consumableItemList.TryGetValue(itemToRemove, out var cQty)) {
                    cQty -= amount;
                    if (cQty > 0) consumableItemList[itemToRemove] = cQty;
                    else consumableItemList.Remove(itemToRemove);
                }
                break;

            case ItemType.Main:
                mainItemList.Remove(itemToRemove);
                break;
        }
    }


    public void ConsumeItem(ItemDataSO itemToConsume) {
        UseItem(itemToConsume);
        RemoveItem(itemToConsume, 1);
    }

    private void UseItem(ItemDataSO data) {
        Item item = Utils.CreateItem(data);
        item.Use();
    }
}
