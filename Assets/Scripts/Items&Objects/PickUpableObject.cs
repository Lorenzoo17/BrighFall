using UnityEngine;

public class PickUpableObject : MonoBehaviour, IInteractable {
    // stats con scriptable object (tipo sprite di UI, nome...)
    public ItemDataSO itemDataSO;

    public void OnInteract(PlayerInteract playerInteract) {
        Debug.Log($"Picked up:{gameObject.name}");
        // Aggiungi ad inventario
        Inventory.Instance.AddItem(this.itemDataSO);

        Destroy(gameObject);
    }
}
