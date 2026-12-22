/* Quick budget estimator for the cost guide. Planning ranges only. */
(function () {
  "use strict";
  var form = document.getElementById("estimator");
  if (!form) return;

  /* Base planning ranges in dollars. Sources are listed under the cost table. */
  var PROJECTS = {
    kitchen: {
      label: "Kitchen remodel",
      tiers: { basic: [11300, 16400], mid: [22500, 32700], high: [28600, 60000] },
      tierNote: { high: "Large or major kitchen remodels in Springfield start around $28,600 to $43,000; custom layouts and premium finishes can go higher." },
      size: false
    },
    bathroom: {
      label: "Bathroom remodel",
      tiers: { basic: [7200, 15300], mid: [14300, 30700], high: [19400, 41900] },
      size: false
    },
    basement: {
      label: "Basement finishing",
      perSqFt: { basic: [37, 48], mid: [48, 58], high: [58, 68] },
      size: true, defaultSize: 800, min: 300, max: 1500
    },
    deck: {
      label: "Deck",
      perSqFt: { basic: [15, 25], mid: [28, 45], high: [45, 60] },
      tierNames: { basic: "Pressure-treated wood", mid: "Mid-range composite", high: "Premium PVC / composite" },
      size: true, defaultSize: 320, min: 100, max: 600
    },
    addition: {
      label: "Room addition",
      perSqFt: { basic: [140, 180], mid: [180, 230], high: [230, 270] },
      size: true, defaultSize: 300, min: 100, max: 800
    }
  };

  var project = form.querySelector("#est-project");
  var tier = form.querySelector("#est-tier");
  var sizeWrap = form.querySelector("#est-size-wrap");
  var size = form.querySelector("#est-size");
  var sizeOut = form.querySelector("#est-size-out");
  var amount = form.querySelector("#est-amount");
  var detail = form.querySelector("#est-detail");
  var extra = form.querySelector("#est-extra");

  function money(n) { return "$" + (Math.round(n / 100) * 100).toLocaleString("en-US"); }

  function updateTierNames(p) {
    Array.prototype.forEach.call(tier.options, function (o) {
      o.textContent = (p.tierNames && p.tierNames[o.value]) || o.dataset.default;
    });
  }

  function update(resetSize) {
    var p = PROJECTS[project.value];
    updateTierNames(p);
    if (p.size) {
      sizeWrap.hidden = false;
      size.min = p.min; size.max = p.max;
      if (resetSize) size.value = p.defaultSize;
      var sq = Number(size.value);
      sizeOut.textContent = sq.toLocaleString("en-US") + " sq ft";
      var r = p.perSqFt[tier.value];
      amount.textContent = money(r[0] * sq) + " to " + money(r[1] * sq);
      detail.textContent = p.label + ", about " + sq.toLocaleString("en-US") + " sq ft, at roughly $" + r[0] + " to $" + r[1] + " per sq ft.";
    } else {
      sizeWrap.hidden = true;
      var t = p.tiers[tier.value];
      amount.textContent = money(t[0]) + " to " + money(t[1]);
      detail.textContent = p.label + ", " + tier.options[tier.selectedIndex].textContent.toLowerCase() + ".";
    }
    var note = p.tierNote && p.tierNote[tier.value];
    extra.textContent = note || "";
    extra.hidden = !note;
  }

  project.addEventListener("change", function () { update(true); });
  tier.addEventListener("change", function () { update(false); });
  size.addEventListener("input", function () { update(false); });
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  update(true);
})();
