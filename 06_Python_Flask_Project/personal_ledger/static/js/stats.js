/* stats.js —— 统计与预算页：月度统计、预算进度与提醒、类别汇总、两个图表 */
(function () {
  "use strict";

  var App = window.App;
  var api = App.api, money = App.money, esc = App.esc, toast = App.toast;
  var $ = function (id) { return document.getElementById(id); };

  // 与 style.css 中的主色保持一致，图表配色跟随页面
  var PALETTE = ["#3b5bdb", "#f08c00", "#0ca678", "#e8590c", "#7048e8"];
  var COLOR_INCOME = "#0f9d76";
  var COLOR_EXPENSE = "#e0483e";
  var COLOR_GRID = "#eef1f6";
  var COLOR_TICK = "#8a94a6";

  var state = { month: document.body.dataset.defaultMonth };
  var trendChart = null;
  var categoryChart = null;

  // -------------------------------------------------------------------------
  // 渲染
  // -------------------------------------------------------------------------

  function renderCards(d) {
    $("statIncome").textContent = "¥" + money(d.income);
    $("statExpense").textContent = "¥" + money(d.expense);
    $("statCount").textContent = "共 " + d.count + " 笔记录";

    var balanceEl = $("statBalance");
    balanceEl.textContent = (d.balance < 0 ? "-" : "") + "¥" + money(Math.abs(d.balance));
    balanceEl.classList.toggle("is-negative", d.balance < 0);

    renderBudget(d);
    renderBanners(d);
  }

  function renderBudget(d) {
    var bar = $("budgetBar");
    var hint = $("budgetHint");
    var valueEl = $("statBudget");

    if (d.budget_status === "unset") {
      valueEl.textContent = "未设置";
      valueEl.className = "stat-value";
      bar.style.width = "0%";
      bar.className = "progress-bar";
      hint.textContent = "请在上方输入月度预算并保存";
      return;
    }

    var pct = Math.min(100, d.budget_ratio * 100);
    bar.style.width = pct.toFixed(1) + "%";
    valueEl.textContent = "¥" + money(d.budget);

    if (d.budget_status === "over") {
      valueEl.className = "stat-value is-expense";
      bar.className = "progress-bar is-over";
      hint.textContent = "已超支 ¥" + money(Math.abs(d.remaining)) +
        "（超出 " + ((d.budget_ratio - 1) * 100).toFixed(1) + "%）";
    } else if (d.budget_status === "warning") {
      valueEl.className = "stat-value is-warn";
      bar.className = "progress-bar is-warn";
      hint.textContent = "已使用 " + (d.budget_ratio * 100).toFixed(0) + "%，剩余 ¥" + money(d.remaining);
    } else {
      valueEl.className = "stat-value";
      bar.className = "progress-bar";
      hint.textContent = "已使用 " + (d.budget_ratio * 100).toFixed(0) + "%，剩余 ¥" + money(d.remaining);
    }
  }

  function renderBanners(d) {
    var monthText = d.month.replace("-", " 年 ") + " 月";
    var over = $("overBanner"), warn = $("warnBanner");
    over.hidden = true;
    warn.hidden = true;
    if (d.budget_status === "over") {
      over.hidden = false;
      $("overBannerText").textContent =
        monthText + "支出 ¥" + money(d.expense) + "，已超出月度预算 ¥" + money(d.budget) +
        "，超支 ¥" + money(Math.abs(d.remaining)) + "。注意控制后续开销。";
    } else if (d.budget_status === "warning") {
      warn.hidden = false;
      $("warnBannerText").textContent =
        monthText + "支出已使用预算的 " + (d.budget_ratio * 100).toFixed(0) + "%，剩余 ¥" +
        money(d.remaining) + "，请留意后续开销。";
    }
  }

  function renderCategoryList(d) {
    var box = $("catList");
    if (!d.category_breakdown.length) {
      box.innerHTML = '<div class="empty"><p class="empty-title">本月还没有支出记录</p>' +
        '<p class="empty-sub">去“记账明细”页记一笔，或切换上方统计月份</p></div>';
      return;
    }
    box.innerHTML = d.category_breakdown.map(function (item, index) {
      var color = PALETTE[index % PALETTE.length];
      return '<div class="cat-row">' +
        '<span class="cat-rank">' + (index + 1) + "</span>" +
        '<span class="cat-name"><i class="cat-dot" style="background:' + color + '"></i>' + esc(item.category) + "</span>" +
        '<span class="cat-amount">¥' + money(item.amount) + "</span>" +
        '<span class="cat-bar"><i style="width:' + Math.max(2, item.percent) + "%;background:" + color + '"></i></span>' +
        '<span class="cat-percent">' + item.percent.toFixed(1) + "%</span>" +
        "</div>";
    }).join("");
  }

  // -------------------------------------------------------------------------
  // 图表
  // -------------------------------------------------------------------------

  function renderTrendChart(d) {
    if (trendChart) { trendChart.destroy(); }
    trendChart = new Chart($("trendChart"), {
      type: "bar",
      data: {
        labels: d.trend.map(function (t) { return t.label; }),
        datasets: [
          {
            label: "收入",
            data: d.trend.map(function (t) { return t.income; }),
            backgroundColor: COLOR_INCOME,
            borderRadius: 6,
            maxBarThickness: 26
          },
          {
            label: "支出",
            data: d.trend.map(function (t) { return t.expense; }),
            backgroundColor: COLOR_EXPENSE,
            borderRadius: 6,
            maxBarThickness: 26
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        interaction: { mode: "index", intersect: false },
        plugins: {
          legend: {
            position: "top",
            align: "end",
            labels: { usePointStyle: true, pointStyle: "circle", boxWidth: 8, boxHeight: 8, color: "#4a5468", font: { size: 12 } }
          },
          tooltip: {
            padding: 10,
            callbacks: {
              label: function (ctx) {
                return " " + ctx.dataset.label + "：¥" + money(ctx.parsed.y);
              }
            }
          }
        },
        scales: {
          x: { grid: { display: false }, ticks: { color: COLOR_TICK } },
          y: {
            beginAtZero: true,
            grid: { color: COLOR_GRID },
            border: { display: false },
            ticks: {
              color: COLOR_TICK,
              callback: function (value) { return "¥" + value; }
            }
          }
        }
      }
    });
  }

  function renderCategoryChart(d) {
    var canvas = $("categoryChart");
    var empty = $("catEmpty");
    if (categoryChart) { categoryChart.destroy(); categoryChart = null; }

    if (!d.category_breakdown.length) {
      canvas.hidden = true;
      empty.hidden = false;
      return;
    }
    canvas.hidden = false;
    empty.hidden = true;

    categoryChart = new Chart(canvas, {
      type: "doughnut",
      data: {
        labels: d.category_breakdown.map(function (item) { return item.category; }),
        datasets: [{
          data: d.category_breakdown.map(function (item) { return item.amount; }),
          backgroundColor: d.category_breakdown.map(function (_item, index) { return PALETTE[index % PALETTE.length]; }),
          borderColor: "#ffffff",
          borderWidth: 3,
          hoverOffset: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: "62%",
        plugins: {
          legend: {
            position: "bottom",
            labels: { usePointStyle: true, pointStyle: "circle", boxWidth: 8, boxHeight: 8, color: "#4a5468", padding: 14, font: { size: 12 } }
          },
          tooltip: {
            padding: 10,
            callbacks: {
              label: function (ctx) {
                var total = ctx.dataset.data.reduce(function (s, v) { return s + v; }, 0);
                var pct = total > 0 ? (ctx.parsed / total * 100).toFixed(1) : "0.0";
                return " " + ctx.label + "：¥" + money(ctx.parsed) + "（" + pct + "%）";
              }
            }
          }
        }
      }
    });
  }

  function render(d) {
    state.month = d.month;
    $("monthPicker").value = d.month;
    $("budgetInput").value = d.budget > 0 ? String(d.budget) : "";
    $("catChartSub").textContent = d.month + " 各支出类别的金额占比";
    renderCards(d);
    renderCategoryList(d);
    renderTrendChart(d);
    renderCategoryChart(d);
  }

  // -------------------------------------------------------------------------
  // 加载与交互
  // -------------------------------------------------------------------------

  function load() {
    return api("/api/stats?month=" + encodeURIComponent(state.month)).then(function (res) {
      render(res.data);
    }).catch(function (err) {
      toast(err.message, "error");
    });
  }

  function init() {
    $("monthPicker").value = state.month;
    $("monthPicker").addEventListener("change", function () {
      if (!$("monthPicker").value) { return; }
      state.month = $("monthPicker").value;
      load();
    });

    $("budgetForm").addEventListener("submit", function (event) {
      event.preventDefault();
      var btn = $("budgetSubmit");
      btn.disabled = true;
      api("/api/budget", { method: "PUT", body: { budget: $("budgetInput").value } }).then(function (res) {
        toast(res.message || "预算已保存");
        return load();
      }).catch(function (err) {
        toast(err.message, "error");
      }).then(function () {
        btn.disabled = false;
      });
    });

    load();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
