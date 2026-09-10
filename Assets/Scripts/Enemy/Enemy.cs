using System.Collections;
using UnityEngine;
using UnityEngine.AI;
using static UnityEngine.EventSystems.EventTrigger;

public class Enemy : MonoBehaviour, IDamageable{

    [Header("Movement")]
    [SerializeField] private float speed;
    [SerializeField] private float stopDistance; // Distanza dalla quale il nemico si ferma (es. per attaccare)
    [SerializeField] private float rotationStep;
    [SerializeField] private float followDistance; // Distanza dalla quale in nemico inizia ad inseguire il target

    [Header("Attack")]
    [SerializeField] private float attackTime;
    [SerializeField] private float attackDamage;
    [SerializeField] private Transform hitBoxOrigin;
    [SerializeField] private float hitBoxRadius;

    [Header("Health")]
    [SerializeField] private float health;
    private float currentHealth;
    [SerializeField] private GameObject hitEffect;

    private bool canAttack = true;

    private Transform target;
    private Rigidbody rb;
    private NavMeshAgent agent;
    private Animator anim;

    [SerializeField] private bool debug;

    // Materiali di partenza per le singole parti del corpo
    private Material[] initialMaterials;
    private MeshRenderer[] renderers; // parti del corpo
    [SerializeField] private Material hitMaterial; // Materiale sostituito quando viene colpito
    private Coroutine hitBlinkCoroutine;

    private void Awake() {
        rb = GetComponent<Rigidbody>();
        agent = GetComponent<NavMeshAgent>();
        anim = GetComponent<Animator>();

        SetUpNavmesh(); // Imposto gli attributi del navmesh sulla base di quelli del nemico

        currentHealth = health;

        // Salvo materiali iniziali per switcharli poi quando viene colpito
        renderers = GetComponentsInChildren<MeshRenderer>();
        initialMaterials = new Material[renderers.Length];

        for (int i = 0; i < renderers.Length; i++) {
            initialMaterials[i] = renderers[i].material;
        }
    }

    private void Start() {
        target = Player.Instance.transform; // Prendo transform del player tramite singleton
    }

    private void Update() {
        if (target == null || agent == null || !agent.enabled) return;

        EasyEnemyAI();

        anim.SetBool("isMoving", agent.velocity != Vector3.zero);
    }

    private void EasyEnemyAI() {
        float distance = Vector3.Distance(transform.position, target.position);

        if (distance > followDistance) return;

        if (distance > stopDistance) {
            agent.SetDestination(target.position);
            agent.updateRotation = true;
        }
        else {
            agent.SetDestination(transform.position);

            // In modo che quando il nemico attacca guarda sempre il player
            agent.updateRotation = false; // disabilito rotazione dell'agent
            transform.LookAt(target.position); // faccio guardare il player fisso
            // Attacco
            Attack();
        }
    }

    private void Attack() {
        if (canAttack) {
            canAttack = false;

            anim.SetTrigger("attack"); // animazione di attacco

            StartCoroutine(PerformAttack());
        }
    }

    private IEnumerator PerformAttack() {
        yield return new WaitForSeconds(0.3f * attackTime);

        Utils.AttackHitBox(this.gameObject, hitBoxRadius, hitBoxOrigin, attackDamage); // In modo che la hitbox agisca nel mezzo dell'animazione e non all'inizio!
        
        yield return new WaitForSeconds(0.7f * attackTime);
        // aggiungere overlapsphere per hitbox

        canAttack = true;
    }

    void IDamageable.TakeDamage(float damage, Vector3 attackDirection) {
        currentHealth -= damage;

        // per evitare piu' coroutine in parallelo
        if (hitBlinkCoroutine != null) {
            StopCoroutine(HitBlinkEffect());
        }
        // effetto di blink
        hitBlinkCoroutine = StartCoroutine(HitBlinkEffect());

        if (hitEffect != null) {
            GameObject hitEffectSpawned = Instantiate(hitEffect, transform.position, Quaternion.identity);
            Destroy(hitEffectSpawned, hitEffectSpawned.GetComponent<ParticleSystem>().main.duration);
        }
        if (debug) Debug.Log("Taken: " + damage);

        if (currentHealth <= 0) {
            if (debug) Debug.Log("Enemy dead");
            // death animation
            // disattivazione collider, rigidbody ecc.
            // distruzione dopo x secondi
            Destroy(gameObject);
        }

        float knockBackStrenght = 1f;
        float knockBackTime = 0.1f;
        StartCoroutine(KnockBack(attackDirection, knockBackStrenght, knockBackTime));
    }
    private IEnumerator KnockBack(Vector3 dir, float strength, float time) {
        if (agent == null || !agent.isOnNavMesh) // Per evitare di far partire la coroutine da nemico morto
            yield break;

        agent.isStopped = true; // Fermo il movimento lungo il path attuale

        float t = 0;
        while (t < time) {
            t += Time.deltaTime;
            agent.Move(dir * (strength / time) * Time.deltaTime); // muovo verso la direzione del knockback
            yield return null;
        }

        agent.isStopped = false;
    }

    private IEnumerator HitBlinkEffect() {
        float blinkTime = .2f;

        // Set materiale hit
        for (int j = 0; j < renderers.Length; j++) {
            renderers[j].material = hitMaterial;
        }

        yield return new WaitForSeconds(blinkTime);

        // Ripristina materiali originali
        for (int j = 0; j < renderers.Length; j++) {
            renderers[j].material = initialMaterials[j];
        }
    }


    private void SetUpNavmesh() {
        if (agent == null) return;

        agent.speed = speed;
    }

    private void OnDrawGizmosSelected() {
        if (hitBoxOrigin == null) return;
        Gizmos.color = Color.red;
        Gizmos.DrawWireSphere(hitBoxOrigin.position, hitBoxRadius);
    }
}
