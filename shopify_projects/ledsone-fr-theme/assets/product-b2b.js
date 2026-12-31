(function () {
  'use strict';

  /* ── Load tier data from Liquid JSON ── */
  var dataEl = document.getElementById('b2b-tier-data');
  if (!dataEl) return;

  var data;
  try { data = JSON.parse(dataEl.textContent); }
  catch (e) { console.error('[B2B] Failed to parse tier data', e); return; }

  var tiers      = data.tiers;          // [{qty, discount, price}, ...]
  var basePrice  = data.basePrice;      // cents — from current variant
  var currency   = data.currencySymbol || '£';

  /* ── DOM refs ── */
  var qtyInput      = document.getElementById('b2b-qty');
  var qtyMinus      = document.getElementById('b2b-qty-minus');
  var qtyPlus       = document.getElementById('b2b-qty-plus');
  var summaryUnit   = document.getElementById('b2b-summary-unit');
  var summaryTotal  = document.getElementById('b2b-summary-total');
  var tierBadge     = document.getElementById('b2b-tier-badge');
  var tierCards     = document.querySelectorAll('.b2b-tier');
  var variantSelect = document.getElementById('b2b-variant-select');
  var variantHidden = document.getElementById('b2b-variant-id');
  var skuEl         = document.getElementById('b2b-sku-value');
  var basePriceEl   = document.getElementById('b2b-base-price');

  /* ── Format money — integer cents to currency string ── */
  function formatMoney(cents) {
    var amount = (cents / 100).toFixed(2);
    /* Strip trailing .00 for whole numbers if preferred — keep for clarity */
    return currency + amount;
  }

  /* ── Find the applicable tier for a given quantity ── */
  function getTierForQty(qty) {
    var activeTier = tiers[0];
    for (var i = 0; i < tiers.length; i++) {
      if (qty >= tiers[i].qty) {
        activeTier = tiers[i];
      }
    }
    return activeTier;
  }

  /* ── Update price summary and highlight active tier card ── */
  function updatePricing(qty) {
    if (!qty || qty < 1) qty = 1;
    var tier = getTierForQty(qty);

    /* Recalculate from base price each time (base price may change on variant switch) */
    var multiplier   = 100 - tier.discount;
    var unitCents    = Math.floor(basePrice * multiplier / 100);
    var totalCents   = unitCents * qty;

    if (summaryUnit)  summaryUnit.textContent  = formatMoney(unitCents);
    if (summaryTotal) summaryTotal.textContent = formatMoney(totalCents);

    /* Update badge */
    if (tierBadge) {
      if (tier.discount > 0) {
        tierBadge.textContent = 'Save ' + tier.discount + '% · BUY ' + tier.qty + '+';
        tierBadge.style.background = '#28a745';
      } else {
        tierBadge.textContent = 'Standard price';
        tierBadge.style.background = '#6b7280';
      }
    }

    /* Highlight active tier card */
    tierCards.forEach(function (card) {
      var cardQty = parseInt(card.getAttribute('data-qty'), 10);
      card.classList.toggle('active', cardQty === tier.qty);
    });
  }

  /* ── Tier card click → set quantity ── */
  tierCards.forEach(function (card) {
    card.addEventListener('click', function () {
      var tierQty = parseInt(card.getAttribute('data-qty'), 10);
      if (qtyInput) {
        qtyInput.value = tierQty;
        updatePricing(tierQty);
      }
    });
  });

  /* ── Quantity +/- buttons ── */
  if (qtyMinus) {
    qtyMinus.addEventListener('click', function () {
      var current = parseInt(qtyInput.value, 10) || 1;
      var next = Math.max(1, current - 1);
      qtyInput.value = next;
      updatePricing(next);
    });
  }
  if (qtyPlus) {
    qtyPlus.addEventListener('click', function () {
      var current = parseInt(qtyInput.value, 10) || 1;
      var next = current + 1;
      qtyInput.value = next;
      updatePricing(next);
    });
  }

  /* ── Quantity typed directly ── */
  if (qtyInput) {
    qtyInput.addEventListener('input', function () {
      var val = parseInt(qtyInput.value, 10);
      if (isNaN(val) || val < 1) val = 1;
      updatePricing(val);
    });
    qtyInput.addEventListener('blur', function () {
      var val = parseInt(qtyInput.value, 10);
      if (isNaN(val) || val < 1) qtyInput.value = 1;
    });
  }

  /* ── Variant selector change → update base price and recalculate ── */
  if (variantSelect) {
    variantSelect.addEventListener('change', function () {
      var selected = variantSelect.options[variantSelect.selectedIndex];
      var newPrice = parseInt(selected.getAttribute('data-price'), 10);
      var newSku   = selected.getAttribute('data-sku') || '';
      var newId    = selected.value;

      if (!isNaN(newPrice)) {
        basePrice = newPrice;
        /* Update displayed base price */
        if (basePriceEl) basePriceEl.textContent = formatMoney(basePrice);
        /* Rebuild tier prices in the tier cards */
        tierCards.forEach(function (card) {
          var pct   = parseInt(card.getAttribute('data-discount'), 10);
          var mult  = 100 - pct;
          var price = Math.floor(basePrice * mult / 100);
          card.setAttribute('data-price', price);
          var priceEl = card.querySelector('.b2b-tier-price');
          if (priceEl) priceEl.textContent = formatMoney(price);
        });
      }
      if (skuEl) skuEl.textContent = newSku || '—';
      if (variantHidden) variantHidden.value = newId;

      var qty = parseInt(qtyInput ? qtyInput.value : 1, 10) || 1;
      updatePricing(qty);
    });
  }

  /* ── Gallery — thumbnail switching ── */
  var thumbBtns   = document.querySelectorAll('.b2b-thumb');
  var mainImages  = document.querySelectorAll('.b2b-main-image');

  thumbBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var idx = parseInt(btn.getAttribute('data-index'), 10);
      thumbBtns.forEach(function (b) { b.classList.remove('active'); });
      mainImages.forEach(function (img) { img.classList.remove('active'); });
      btn.classList.add('active');
      if (mainImages[idx]) mainImages[idx].classList.add('active');
    });
  });

  /* ── Tab switching ── */
  var tabBtns   = document.querySelectorAll('.b2b-tab-btn');
  var tabPanels = document.querySelectorAll('.b2b-tab-panel');

  tabBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = btn.getAttribute('data-tab');
      tabBtns.forEach(function (b) {
        b.classList.remove('active');
        b.setAttribute('aria-selected', 'false');
      });
      tabPanels.forEach(function (p) { p.classList.remove('active'); });
      btn.classList.add('active');
      btn.setAttribute('aria-selected', 'true');
      var panel = document.getElementById('b2b-tab-' + target);
      if (panel) panel.classList.add('active');
    });
  });

  /* ── Glightbox init ── */
  if (typeof GLightbox !== 'undefined') {
    GLightbox({ selector: '.b2b-zoom-link', touchNavigation: true });
  }

  /* ── Init pricing on load ── */
  updatePricing(1);

})();
