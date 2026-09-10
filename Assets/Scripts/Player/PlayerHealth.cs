using System;
using System.Collections;
using UnityEngine;

public class PlayerHealth : MonoBehaviour, IDamageable {

    public EventHandler OnHealthChanged; // Evento richiamato da UI per aggiornare barra vita

    [SerializeField] private float health;
    private float currentHealth;
    [SerializeField] private GameObject shieldBlockEffect;

    [SerializeField] private bool debug;

    // Materiali di partenza per le singole parti del corpo
    private Material[] initialMaterials;
    private MeshRenderer[] renderers; // parti del corpo
    [SerializeField] private Material hitMaterial; // Materiale sostituito quando viene colpito
    private Coroutine hitBlinkCoroutine;

    public float GetCurrentHealth() => currentHealth;
    public float GetHealthPercentage() {
        return (currentHealth / health) * 100f;
    }

    public float GetMaxHealth() => health;

    public void SetCurrentHealth(float value) {
        currentHealth = value;
    }

    public void SetHealth(float value) {
        health = value;
    }

    private void Awake() {
        SetCurrentHealth(health);


        // Salvo materiali iniziali per switcharli poi quando viene colpito
        renderers = GetComponentsInChildren<MeshRenderer>();
        initialMaterials = new Material[renderers.Length];

        for (int i = 0; i < renderers.Length; i++) {
            initialMaterials[i] = renderers[i].material;
        }
    }

    public void TakeDamage(float damage, Vector3 attackDirection) {
        bool isShielding = Player.Instance.PlayerCurrentState == Player.PlayerState.Shielding;

        // -attackDirection in quanto l'attacco arriva verso il player, quindi il vettore del colpo va invertito per avere la direzione del nemico.
        Vector3 incomingDirection = -attackDirection;
        float shieldingAngle = Vector3.Angle(Player.Instance.playerController.GetFaceDirection(), incomingDirection);

        float shieldMaxAngle = 50f; // Angolo massimo entro il quale lo scudo para i colpi

        bool shieldBlocks = isShielding && shieldingAngle < shieldMaxAngle;
        Debug.Log("shielding: " + isShielding + " ; angle: " + shieldingAngle);

        if (!shieldBlocks) {
            currentHealth -= damage;
            if (currentHealth <= 0) currentHealth = 0;

            // Effetto blink
            if(hitBlinkCoroutine != null) { // per evitare inizio di piu' coroutine in parallelo
                StopCoroutine(HitBlinkEffect());
            }
            hitBlinkCoroutine = StartCoroutine(HitBlinkEffect());
        }
        else {
            if(shieldBlockEffect != null) {
                Vector3 shieldPosition = Player.Instance.playerCombat.GetshieldHolderUpTransformPosition();

                GameObject shieldBlockEffectSpawned = Instantiate(shieldBlockEffect, shieldPosition, Quaternion.identity);
                Destroy(shieldBlockEffectSpawned, shieldBlockEffectSpawned.GetComponent<ParticleSystem>().main.duration);
            }
        }

        // Riduco effetto knockback se sono in shielding e attacking, questo perche li rb.velocity e' nulla, 
        // quindi l'effetto nel knockback e' molto superiore
        bool stateReducesKnockback =
           Player.Instance.PlayerCurrentState == Player.PlayerState.Shielding ||
           Player.Instance.PlayerCurrentState == Player.PlayerState.Attacking;

        float knockBackForce = stateReducesKnockback ? 3f : 15f;

        KnockBack(attackDirection, knockBackForce); // Applico knockback

        // il ? -> se non ci sono sottoscrizioni non da errore
        OnHealthChanged?.Invoke(this, EventArgs.Empty);

        if(debug) Debug.Log("Player was hit, health: " + currentHealth);

        if(currentHealth <= 0) {
            if(debug) Debug.Log("Player dead");
        }
    }

    private IEnumerator HitBlinkEffect() {
        int n_blink = 2;
        float blinkTime = .1f;

        for(int i = 0; i < n_blink; i++) {
            // Set materiale hit
            for (int j = 0; j < renderers.Length; j++) {
                renderers[j].material = hitMaterial;
            }

            yield return new WaitForSeconds(blinkTime);

            // Ripristina materiali originali
            for (int j = 0; j < renderers.Length; j++) {
                renderers[j].material = initialMaterials[j];
            }

            yield return new WaitForSeconds(blinkTime);
        }
    }

    private void KnockBack(Vector3 attackDirection, float knockBackForce) {
        if (Player.Instance.PlayerCurrentState != Player.PlayerState.Jumping) { // Mentre salta il knockback non viene applicato
            this.GetComponent<Rigidbody>().AddForce(attackDirection * knockBackForce, ForceMode.Impulse);
        }
    }
}
