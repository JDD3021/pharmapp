document.addEventListener("DOMContentLoaded", function() {
    // Variables globales
    let produitsSelectionnes = [];
    let totalCommande = 0;
    let nombreArticles = 0;

    // Initialisation
    initializeComponents();

    function initializeComponents() {
        initializeSelect2();
        initializeEventListeners();
        updateSummary();
    }

    function initializeSelect2() {
        // Initialisation des dropdowns filtrables
        $('.filter-dropdown').select2({
            placeholder: function() {
                return $(this).data('placeholder') || "Rechercher...";
            },
            allowClear: true,
            width: '100%',
            language: {
                noResults: function() {
                    return "Aucun résultat trouvé";
                },
                searching: function() {
                    return "Recherche en cours...";
                }
            }
        });
    }

    function initializeEventListeners() {
        // Gestion de la sélection du client
        $("#client-select").on("change", handleClientSelection);

        // Gestion de l'ajout de produit
        $("#ajouter-produit").addEventListener("click", handleAddProduct);

        // Gestion du nouveau client
        $("#ajouter-nouveau-client").addEventListener("click", () => {
            $("#nouveauClientModal").modal('show');
        });

        // Gestion de l'enregistrement du nouveau client
        $("#btn-enregistrer-client").addEventListener("click", handleSaveNewClient);

        // Gestion de la soumission du formulaire
        $("#venteForm").addEventListener("submit", handleFormSubmit);

        // Gestion du reset
        $("#btn-reset").addEventListener("click", handleReset);

        // Gestion du vidage du panier
        $("#vider-panier").addEventListener("click", handleClearCart);

        // Validation en temps réel du formulaire nouveau client
        $("#nouveauClientForm input").forEach(input => {
            input.addEventListener("blur", validateField);
        });
    }

    function handleClientSelection() {
        const select = document.getElementById("client-select");
        const selectedOption = select.options[select.selectedIndex];
        const clientInfoCard = document.getElementById("client-info-card");
        
        if (selectedOption && selectedOption.value) {
            const nom = selectedOption.dataset.nom || '';
            const prenoms = selectedOption.dataset.prenoms || '';
            const telephone = selectedOption.dataset.telephone || '';
            const adresse = selectedOption.dataset.adresse || '';
            
            document.getElementById("client-nom-prenoms").textContent = `${nom} ${prenoms}`;
            document.getElementById("client-telephone").textContent = telephone;
            document.getElementById("client-adresse").textContent = adresse;
            
            clientInfoCard.style.display = "block";
            clientInfoCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            clientInfoCard.style.display = "none";
        }
        
        updateFormValidation();
    }

    function handleAddProduct(e) {
        e.preventDefault();
        
        const produitSelect = document.getElementById("produit-select");
        const quantiteInput = document.getElementById("quantite");
        const selectedOption = produitSelect.options[produitSelect.selectedIndex];
        
        if (!selectedOption.value) {
            showNotification("Veuillez sélectionner un produit", "warning");
            return;
        }
        
        const quantite = parseInt(quantiteInput.value);
        if (quantite <= 0) {
            showNotification("La quantité doit être supérieure à 0", "warning");
            return;
        }
        
        const stock = parseInt(selectedOption.dataset.stock);
        if (quantite > stock) {
            showNotification(`Stock insuffisant. Disponible: ${stock}`, "danger");
            return;
        }
        
        // Vérifier si le produit existe déjà
        const produitId = selectedOption.value;
        const existingIndex = produitsSelectionnes.findIndex(p => p.id === produitId);
        
        if (existingIndex >= 0) {
            const nouvelleQuantite = produitsSelectionnes[existingIndex].quantite + quantite;
            if (nouvelleQuantite > stock) {
                showNotification(`Stock insuffisant. Disponible: ${stock}`, "danger");
                return;
            }
            produitsSelectionnes[existingIndex].quantite = nouvelleQuantite;
            updateProductRow(produitId);
        } else {
            const produit = {
                id: produitId,
                nom: selectedOption.dataset.nom,
                prix: parseFloat(selectedOption.dataset.prix),
                quantite: quantite,
                stock: stock
            };
            produitsSelectionnes.push(produit);
            addProductRow(produit);
        }
        
        // Reset des champs
        $("#produit-select").val(null).trigger('change');
        quantiteInput.value = 1;
        
        updateSummary();
        updateFormValidation();
        
        showNotification("Produit ajouté avec succès", "success");
    }

    function addProductRow(produit) {
        const tbody = document.getElementById("produits-tbody");
        const emptyState = document.getElementById("empty-state");
        
        if (emptyState) {
            emptyState.style.display = "none";
        }
        
        const total = produit.prix * produit.quantite;
        
        const row = document.createElement("tr");
        row.className = "product-row";
        row.dataset.productId = produit.id;
        row.innerHTML = `
            <td>
                <div class="fw-semibold">${produit.nom}</div>
                <small class="text-muted">Stock disponible: ${produit.stock}</small>
            </td>
            <td class="fw-medium">${formatPrice(produit.prix)} CFA</td>
            <td>
                <div class="d-flex align-items-center">
                    <button type="button" class="btn btn-outline-secondary btn-sm me-2 btn-decrease">
                        <i class="bi bi-dash"></i>
                    </button>
                    <span class="fw-semibold mx-2 quantity-display">${produit.quantite}</span>
                    <button type="button" class="btn btn-outline-secondary btn-sm ms-2 btn-increase">
                        <i class="bi bi-plus"></i>
                    </button>
                </div>
            </td>
            <td class="text-end fw-bold text-success product-total">${formatPrice(total)} CFA</td>
            <td class="text-center">
                <button type="button" class="btn btn-outline-danger btn-sm btn-remove" title="Supprimer">
                    <i class="bi bi-trash"></i>
                </button>
            </td>
            <input type="hidden" name="produits[]" value='{"id":"${produit.id}","quantite":${produit.quantite}}'>
        `;
        
        tbody.appendChild(row);
        
        // Event listeners pour cette ligne
        row.querySelector(".btn-remove").addEventListener("click", () => removeProduct(produit.id));
        row.querySelector(".btn-increase").addEventListener("click", () => updateQuantity(produit.id, 1));
        row.querySelector(".btn-decrease").addEventListener("click", () => updateQuantity(produit.id, -1));
        
        // Show vider panier button
        document.getElementById("vider-panier").style.display = "block";
    }

    function updateProductRow(produitId) {
        const row = document.querySelector(`tr[data-product-id="${produitId}"]`);
        const produit = produitsSelectionnes.find(p => p.id === produitId);
        
        if (row && produit) {
            const total = produit.prix * produit.quantite;
            row.querySelector(".quantity-display").textContent = produit.quantite;
            row.querySelector(".product-total").textContent = `${formatPrice(total)} CFA`;
            row.querySelector('input[type="hidden"]').value = `{"id":"${produit.id}","quantite":${produit.quantite}}`;
        }
    }

    function updateQuantity(produitId, delta) {
        const produit = produitsSelectionnes.find(p => p.id === produitId);
        if (!produit) return;
        
        const newQuantity = produit.quantite + delta;
        
        if (newQuantity <= 0) {
            removeProduct(produitId);
            return;
        }
        
        if (newQuantity > produit.stock) {
            showNotification(`Stock insuffisant. Disponible: ${produit.stock}`, "warning");
            return;
        }
        
        produit.quantite = newQuantity;
        updateProductRow(produitId);
        updateSummary();
    }

    function removeProduct(produitId) {
        const row = document.querySelector(`tr[data-product-id="${produitId}"]`);
        if (row) {
            row.classList.add("removing");
            setTimeout(() => {
                row.remove();
                produitsSelectionnes = produitsSelectionnes.filter(p => p.id !== produitId);
                updateSummary();
                updateFormValidation();
                
                if (produitsSelectionnes.length === 0) {
                    showEmptyState();
                }
            }, 200);
        }
    }

    function showEmptyState() {
        const tbody = document.getElementById("produits-tbody");
        const emptyState = document.getElementById("empty-state");
        
        if (emptyState) {
            emptyState.style.display = "table-row";
        }
        
        document.getElementById("vider-panier").style.display = "none";
    }

    function updateSummary() {
        totalCommande = 0;
        nombreArticles = 0;
        
        produitsSelectionnes.forEach(produit => {
            totalCommande += produit.prix * produit.quantite;
            nombreArticles += produit.quantite;
        });
        
        document.getElementById("total-articles").textContent = nombreArticles;
        document.getElementById("sous-total").textContent = `${formatPrice(totalCommande)} CFA`;
        document.getElementById("total-commande").textContent = `${formatPrice(totalCommande)} CFA`;
        document.getElementById("produit-count").textContent = produitsSelectionnes.length;
    }

    function updateFormValidation() {
        const clientSelected = document.getElementById("client-select").value;
        const hasProducts = produitsSelectionnes.length > 0;
        const finalizerButton = document.getElementById("btn-finaliser-commande");
        
        if (clientSelected && hasProducts) {
            finalizerButton.disabled = false;
            finalizerButton.classList.remove("btn-outline-success");
            finalizerButton.classList.add("btn-success");
        } else {
            finalizerButton.disabled = true;
            finalizerButton.classList.remove("btn-success");
            finalizerButton.classList.add("btn-outline-success");
        }
    }

    function handleSaveNewClient(e) {
        e.preventDefault();
        
        const form = document.getElementById("nouveauClientForm");
        const formData = new FormData(form);
        
        if (!validateNewClientForm()) {
            return;
        }
        
        const button = e.target;
        button.classList.add("btn-loading");
        button.disabled = true;
        
        // Simulation de sauvegarde (remplacer par un appel AJAX réel)
        setTimeout(() => {
            const newClient = {
                id: Date.now(), // Simulation d'un ID
                nom: formData.get('nom'),
                prenoms: formData.get('prenoms'),
                contact: formData.get('contact'),
                adresse: formData.get('adresse')
            };
            
            addNewClientToSelect(newClient);
            
            button.classList.remove("btn-loading");
            button.disabled = false;
            
            $("#nouveauClientModal").modal('hide');
            $("#successModal").modal('show');
            
            form.reset();
            clearFormValidation();
            
        }, 1000);
    }

    function validateNewClientForm() {
        const form = document.getElementById("nouveauClientForm");
        const requiredFields = form.querySelectorAll('input[required]');
        let isValid = true;
        
        requiredFields.forEach(field => {
            if (!field.value.trim()) {
                markFieldAsInvalid(field, "Ce champ est requis");
                isValid = false;
            } else {
                markFieldAsValid(field);
            }
        });
        
        return isValid;
    }

    function validateField(e) {
        const field = e.target;
        if (field.hasAttribute('required') && !field.value.trim()) {
            markFieldAsInvalid(field, "Ce champ est requis");
        } else {
            markFieldAsValid(field);
        }
    }

    function markFieldAsInvalid(field, message) {
        field.classList.remove("is-valid");
        field.classList.add("is-invalid");
        
        let feedback = field.parentNode.querySelector(".invalid-feedback");
        if (!feedback) {
            feedback = document.createElement("div");
            feedback.className = "invalid-feedback";
            field.parentNode.appendChild(feedback);
        }
        feedback.textContent = message;
    }

    function markFieldAsValid(field) {
        field.classList.remove("is-invalid");
        field.classList.add("is-valid");
        
        const feedback = field.parentNode.querySelector(".invalid-feedback");
        if (feedback) {
            feedback.remove();
        }
    }

    function clearFormValidation() {
        const form = document.getElementById("nouveauClientForm");
        form.querySelectorAll(".is-valid, .is-invalid").forEach(field => {
            field.classList.remove("is-valid", "is-invalid");
        });
        form.querySelectorAll(".invalid-feedback").forEach(feedback => {
            feedback.remove();
        });
    }

    function addNewClientToSelect(client) {
        const select = document.getElementById("client-select");
        const option = new Option(`${client.nom} ${client.prenoms}`, client.id);
        option.dataset.nom = client.nom;
        option.dataset.prenoms = client.prenoms;
        option.dataset.telephone = client.contact;
        option.dataset.adresse = client.adresse;
        
        select.appendChild(option);
        $(select).val(client.id).trigger('change');
    }

    function handleReset() {
        if (confirm("Êtes-vous sûr de vouloir réinitialiser le formulaire ?")) {
            // Reset sélections
            $("#client-select").val(null).trigger('change');
            $("#produit-select").val(null).trigger('change');
            
            // Reset produits
            produitsSelectionnes = [];
            document.getElementById("produits-tbody").innerHTML = `
                <tr id="empty-state">
                    <td colspan="5" class="text-center text-muted py-4">
                        <i class="bi bi-basket3 fs-1 d-block mb-2"></i>
                        Aucun produit sélectionné
                    </td>
                </tr>
            `;
            
            updateSummary();
            updateFormValidation();
            
            document.getElementById("client-info-card").style.display = "none";
            
            showNotification("Formulaire réinitialisé", "info");
        }
    }

    function handleClearCart() {
        if (confirm("Êtes-vous sûr de vouloir vider le panier ?")) {
            produitsSelectionnes = [];
            document.getElementById("produits-tbody").innerHTML = `
                <tr id="empty-state">
                    <td colspan="5" class="text-center text-muted py-4">
                        <i class="bi bi-basket3 fs-1 d-block mb-2"></i>
                        Aucun produit sélectionné
                    </td>
                </tr>
            `;
            
            updateSummary();
            updateFormValidation();
            
            showNotification("Panier vidé", "info");
        }
    }

    function handleFormSubmit(e) {
        e.preventDefault();
        
        if (!validateForm()) {
            return;
        }
        
        const button = document.getElementById("btn-finaliser-commande");
        button.classList.add("btn-loading");
        button.disabled = true;
        
        // Soumettre le formulaire après un délai
        setTimeout(() => {
            e.target.submit();
        }, 500);
    }

    function validateForm() {
        const clientSelected = document.getElementById("client-select").value;
        const hasProducts = produitsSelectionnes.length > 0;
        
        if (!clientSelected) {
            showNotification("Veuillez sélectionner un client", "warning");
            document.getElementById("client-select").focus();
            return false;
        }
        
        if (!hasProducts) {
            showNotification("Veuillez ajouter au moins un produit", "warning");
            document.getElementById("produit-select").focus();
            return false;
        }
        
        return true;
    }

    function formatPrice(price) {
        return new Intl.NumberFormat('fr-FR').format(price);
    }

    function showNotification(message, type = 'success') {
        // Supprimer les notifications existantes
        document.querySelectorAll('.notification-toast').forEach(el => el.remove());
        
        const notification = document.createElement('div');
        notification.className = `alert alert-${type} alert-dismissible fade show position-fixed notification-toast`;
        notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px; max-width: 400px;';
        
        const icons = {
            success: 'check-circle',
            danger: 'exclamation-triangle',
            warning: 'exclamation-triangle',
            info: 'info-circle'
        };
        
        notification.innerHTML = `
            <i class="bi bi-${icons[type] || 'info-circle'} me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        `;
        
        document.body.appendChild(notification);
        
        // Auto-dismiss après 5 secondes
        setTimeout(() => {
            if (notification.parentNode) {
                notification.classList.remove('show');
                setTimeout(() => {
                    if (notification.parentNode) {
                        notification.remove();
                    }
                }, 150);
            }
        }, 5000);
    }

    // Helper function pour convertir NodeList en Array
    function $(selector) {
        if (typeof selector === 'string') {
            const elements = document.querySelectorAll(selector);
            return elements.length === 1 ? elements[0] : elements;
        }
        return selector;
    }

    // Ajouter méthodes jQuery-like
    if (typeof $.fn === 'undefined') {
        $.fn = {};
    }
});