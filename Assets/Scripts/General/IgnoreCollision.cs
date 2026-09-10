using UnityEngine;

public class IgnoreCollision : MonoBehaviour {

    private Collider entityCollider;

    private void Start() {
        entityCollider = GetComponent<Collider>();

        Collider playerCollider = Player.Instance.gameObject.GetComponent<Collider>();

        Physics.IgnoreCollision(entityCollider, playerCollider, true);
    }
}
