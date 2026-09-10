using System.Collections;
using UnityEngine;

public class PlayerCombat : MonoBehaviour {

    [SerializeField] private float attackTime;
    private bool canAttack; // visto in InputManager

    [SerializeField] private Transform weaponHolderTransform;
    [SerializeField] private float checkEnemiesDistance;

    [SerializeField] private Transform hitBoxOrigin; // Da dove far partire l'overlapsphere
    [SerializeField] private float hitBoxRadius;  // il raggio della sfera

    [SerializeField] private Transform shieldHolder;
    [SerializeField] private Transform shieldHolderUpTransform;
    private Vector3 shieldHolderStartingPosition;
    private bool usingShield;
    public bool IsUsingShield() => usingShield;
    public Vector3 GetshieldHolderUpTransformPosition() => shieldHolderUpTransform.position; // Richiamato in PlayerHealth

    private void Awake() {

        canAttack = true;
        shieldHolderStartingPosition = shieldHolder.localPosition;
    }

    public void HideWeaponAndShield(bool value) { // Richiamato in PlayerInteract al grab e rialascio-> tanto li non puo' attaccare
        shieldHolder.gameObject.SetActive(!value);
        weaponHolderTransform.gameObject.SetActive(!value);
    }

    public void Attack() {
        // se sta trasportando oggetto non puo' attaccare (impostato in PlayerInteract.cs)
        if (Player.Instance.PlayerCurrentState == Player.PlayerState.Holding) return; 

        if (canAttack) {
            // tolgo scudo
            ShieldDown();

            canAttack = false;

            // RotateTowardsClosestEnemy(); // da rivedere

            Player.Instance.PlayerAnimator().SetTrigger("attack"); // animazione di attacco

            StartCoroutine(PerformAttack());
        }
    }

    public void Shield(bool up) { // Richiamato in input manager
        if (Player.Instance.PlayerCurrentState == Player.PlayerState.Holding) return;

        if (!canAttack) return; // mentre sta attaccando non posso alzare lo scudo (avviene quando canattack e' false)

        if (up) {
            ShieldUp();
        }
        else {
            ShieldDown();
        }
    }

    private void ShieldUp() {
        usingShield = true;
        shieldHolder.localPosition = shieldHolderUpTransform.localPosition;
        shieldHolder.localRotation = Quaternion.Euler(0f, 0f, 180f);
        Player.Instance.PlayerAnimator().SetBool("useShield", true);
        Player.Instance.PlayerCurrentState = Player.PlayerState.Shielding;
    }

    private void ShieldDown() {
        usingShield = false;
        shieldHolder.localPosition = shieldHolderStartingPosition;
        shieldHolder.localRotation = Quaternion.Euler(0f, 0f, 90f);
        Player.Instance.PlayerAnimator().SetBool("useShield", false);
        Player.Instance.PlayerCurrentState = Player.PlayerState.Idle; // Ritorno in idle, poi se mi muovo o attacco dopo vado direttamente in quello stato senza problemi
    }

    private IEnumerator PerformAttack() {
        // Imposto attacco (per evitare a player di muoversi in PlayerController)
        Player.PlayerState previousState = Player.Instance.PlayerCurrentState;
        Player.Instance.PlayerCurrentState = Player.PlayerState.Attacking;

        yield return new WaitForSeconds(attackTime * .3f);

        // Richiamo metodo statico
        float attackDamage = 5f; // dipendera' da equipment
        Utils.AttackHitBox(this.gameObject, hitBoxRadius, hitBoxOrigin, attackDamage); // In modo che la hitbox agisca nel mezzo dell'animazione e non all'inizio!

        yield return new WaitForSeconds(attackTime * .7f);

        // Ritorno in idle
        Player.Instance.PlayerCurrentState = previousState;
        canAttack = true; // Puo di nuovo attaccare
    }

    // Per ora sostituito con metodo in Utils
    private void AttackHitBox() {
        if (hitBoxOrigin == null) return;

        Collider[] hitColliders = Physics.OverlapSphere(hitBoxOrigin.position, hitBoxRadius);

        foreach(Collider entityCollider in hitColliders) {
            GameObject entity = entityCollider.gameObject;

            if (entity.gameObject == this.gameObject) continue; // Per non colpire me stesso

            if(entity.TryGetComponent<IDamageable>(out IDamageable entityDamageable)) {
                float attackDamage = 5f;
                Vector3 attackDirection = (entity.transform.position - transform.position).normalized;
                entityDamageable.TakeDamage(attackDamage, attackDirection);
            }
        }
    }

    private void RotateTowardsClosestEnemy() {
        Collider[] hitColliders = Physics.OverlapSphere(transform.position, checkEnemiesDistance);

        Transform closestEnemy = null;

        float minDistance = 999f;
        // Trovo il nemico piu' vicino
        foreach (Collider collider in hitColliders) {
            if (collider.gameObject.CompareTag("Enemy")) {
                float distance = Vector3.Distance(transform.position, collider.gameObject.transform.position);
                if (distance < minDistance) {
                    closestEnemy = collider.gameObject.transform;
                    minDistance = distance;
                }
            }
        }

        if(closestEnemy != null) {
            Vector3 direction = closestEnemy.gameObject.transform.position - transform.position;
            direction.y = 0f;
            direction.Normalize();
            transform.rotation = Quaternion.LookRotation(direction);
            Player.Instance.playerController.SetFaceDirection(direction);
        }
    }

    private void OnDrawGizmosSelected() {
        if (hitBoxOrigin == null) return;
        Gizmos.color = Color.red;
        Gizmos.DrawWireSphere(hitBoxOrigin.position, hitBoxRadius);
    }
}
