/* app.js —— 记账明细页：记一笔、筛选、分页、修改、删除、导出 CSV、本月概览 */
(function () {
  "use strict";

  var App = window.App;
  var api = App.api, money = App.money, esc = App.esc, toast = App.toast;

  var $ = function (id) { return document.getElementById(id); };

  var state = {
    categories: [],
    defaultMonth: document.body.dataset.defaultMonth,
    page: 1,
    pageSize: 10,
    records: [],
    total: 0,
    summary: { income: 0, expense: 0, balance: 0 },
    pendingDeleteId: null
  };

  // -------------------------------------------------------------------------
  // 小工具
  // -------------------------------------------------------------------------

  function pad2(n) { return n < 10 ? "0" + n : "" + n; }

  function todayStr() {
    var d = new Date();
    return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
  }

  function currentFilters() {
    return {
      start: $("fStart").value,
      end: $("fEnd").value,
      category: $("fCategory").value,
      type: $("fType").value
    };
  }

  function filterQuery() {
    var params = new URLSearchParams();
    var f = currentFilters();
    Object.keys(f).forEach(function (key) {
      if (f[key]) { params.set(key, f[key]); }
    });
    return params.toString();
  }

  function findRecord(id) {
    for (var i = 0; i < state.records.length; i++) {
      if (state.records[i].id === id) { return state.records[i]; }
    }
    return null;
  }

  // -------------------------------------------------------------------------
  // 数据加载
  // -------------------------------------------------------------------------

  function loadMeta() {
    return api("/api/meta").then(function (res) {
      state.categories = res.data.categories;
      state.defaultMonth = res.data.default_month;
      var options = state.categories.map(function (c) {
        return '<option value="' + esc(c) + '">' + esc(c) + "</option>";
      }).join("");
      $("addCategory").innerHTML = options;
      $("editCategory").innerHTML = options;
      $("fCategory").innerHTML = '<option value="">全部类别</option>' + options;
    });
  }

  function loadOverview() {
    return api("/api/stats?month=" + encodeURIComponent(state.defaultMonth)).then(function (res) {
      var d = res.data;
      $("ovMonthLabel").textContent = d.month.replace("-", " 年 ") + " 月";
      $("ovExpense").textContent = "¥" + money(d.expense);
      $("ovIncome").textContent = "¥" + money(d.income);

      var balanceEl = $("ovBalance");
      balanceEl.textContent = (d.balance < 0 ? "-" : "") + "¥" + money(Math.abs(d.balance));
      balanceEl.classList.toggle("is-negative", d.balance < 0);

      var budgetEl = $("ovBudget");
      if (d.budget_status === "unset") {
        budgetEl.textContent = "未设置";
        budgetEl.className = "stat-value";
      } else if (d.budget_status === "over") {
        budgetEl.textContent = "已超支 ¥" + money(Math.abs(d.remaining));
        budgetEl.className = "stat-value is-expense";
      } else if (d.budget_status === "warning") {
        budgetEl.textContent = "剩余 ¥" + money(d.remaining);
        budgetEl.className = "stat-value is-warn";
      } else {
        budgetEl.textContent = "剩余 ¥" + money(d.remaining);
        budgetEl.className = "stat-value";
      }
    });
  }

  function loadRecords() {
    var qs = filterQuery();
    return api("/api/records" + (qs ? "?" + qs : "")).then(function (res) {
      state.records = res.data.records;
      state.total = res.data.count;
      state.summary = { income: res.data.income, expense: res.data.expense, balance: res.data.balance };
      var totalPages = Math.max(1, Math.ceil(state.total / state.pageSize));
      if (state.page > totalPages) { state.page = totalPages; }
      renderTable();
      renderPager();
      renderSummary();
    });
  }

  // -------------------------------------------------------------------------
  // 渲染
  // -------------------------------------------------------------------------

  function renderTable() {
    var tbody = $("recordBody");
    var start = (state.page - 1) * state.pageSize;
    var rows = state.records.slice(start, start + state.pageSize);

    if (!rows.length) {
      var hasFilter = filterQuery() !== "";
      tbody.innerHTML = '<tr><td colspan="7"><div class="empty">' +
        '<p class="empty-title">' + (hasFilter ? "没有符合筛选条件的记录" : "账本还是空的") + "</p>" +
        '<p class="empty-sub">' + (hasFilter ? "换一组日期、类别或类型试试，或点“重置”查看全部" : "在上方“记一笔”添加第一条记录") + "</p>" +
        "</div></td></tr>";
      return;
    }

    tbody.innerHTML = rows.map(function (r) {
      var isIncome = r.type === "收入";
      return '<tr data-id="' + r.id + '">' +
        '<td class="cell-id">' + r.id + "</td>" +
        '<td class="cell-date">' + esc(r.date) + "</td>" +
        '<td><span class="cat-tag">' + esc(r.category) + "</span></td>" +
        '<td><span class="badge ' + (isIncome ? "badge-income" : "badge-expense") + '">' + esc(r.type) + "</span></td>" +
        '<td class="num ' + (isIncome ? "amount-income" : "amount-expense") + '">' +
          (isIncome ? "+" : "-") + money(r.amount) + "</td>" +
        '<td class="cell-note">' + (r.note ? esc(r.note) : '<span class="muted">—</span>') + "</td>" +
        '<td class="ops">' +
          '<button type="button" class="link-btn" data-act="edit" data-id="' + r.id + '">编辑</button>' +
          '<button type="button" class="link-btn link-danger" data-act="del" data-id="' + r.id + '">删除</button>' +
        "</td></tr>";
    }).join("");
  }

  function renderPager() {
    var totalPages = Math.max(1, Math.ceil(state.total / state.pageSize));
    var pager = $("pager");
    if (state.total <= state.pageSize) {
      pager.innerHTML = "";
      return;
    }
    pager.innerHTML =
      '<button type="button" class="page-btn" data-page="' + (state.page - 1) + '"' + (state.page <= 1 ? " disabled" : "") + ">上一页</button>" +
      '<span class="page-info">第 ' + state.page + " / " + totalPages + " 页</span>" +
      '<button type="button" class="page-btn" data-page="' + (state.page + 1) + '"' + (state.page >= totalPages ? " disabled" : "") + ">下一页</button>";
  }

  function renderSummary() {
    $("listSub").textContent = "共 " + state.total + " 条记录";
    $("filterSummary").innerHTML =
      "当前结果合计：收入 <strong class=\"amount-income\">¥" + money(state.summary.income) + "</strong>" +
      " · 支出 <strong class=\"amount-expense\">¥" + money(state.summary.expense) + "</strong>" +
      " · 结余 <strong>¥" + money(state.summary.balance) + "</strong>";
  }

  // -------------------------------------------------------------------------
  // 记一笔
  // -------------------------------------------------------------------------

  function initAddForm() {
    $("addDate").value = todayStr();
    App.initSegmented($("addTypeSeg"));

    $("addReset").addEventListener("click", function () {
      $("addForm").reset();
      $("addDate").value = todayStr();
      App.setSegmented($("addTypeSeg"), "支出");
      $("addAmount").focus();
    });

    $("addForm").addEventListener("submit", function (event) {
      event.preventDefault();
      var payload = {
        type: $("addType").value,
        date: $("addDate").value,
        category: $("addCategory").value,
        amount: $("addAmount").value,
        note: $("addNote").value
      };
      var btn = $("addSubmit");
      btn.disabled = true;
      api("/api/records", { method: "POST", body: payload }).then(function (res) {
        toast(res.message || "已记入账本");
        $("addAmount").value = "";
        $("addNote").value = "";
        state.page = 1;
        return Promise.all([loadRecords(), loadOverview()]);
      }).catch(function (err) {
        toast(err.message, "error");
      }).then(function () {
        btn.disabled = false;
      });
    });
  }

  // -------------------------------------------------------------------------
  // 筛选、分页、导出
  // -------------------------------------------------------------------------

  function applyFilters() {
    state.page = 1;
    loadRecords().catch(function (err) { toast(err.message, "error"); });
  }

  function initFilters() {
    $("btnFilter").addEventListener("click", applyFilters);
    ["fStart", "fEnd", "fCategory", "fType"].forEach(function (id) {
      $(id).addEventListener("change", applyFilters);
    });
    $("btnReset").addEventListener("click", function () {
      $("fStart").value = "";
      $("fEnd").value = "";
      $("fCategory").value = "";
      $("fType").value = "";
      applyFilters();
    });
    $("btnExport").addEventListener("click", function () {
      var qs = filterQuery();
      // 直接交给浏览器下载，服务端会按当前筛选条件生成 CSV
      window.location.href = "/api/export" + (qs ? "?" + qs : "");
      toast("已按当前筛选条件导出 CSV");
    });
    $("pager").addEventListener("click", function (event) {
      var btn = event.target.closest(".page-btn");
      if (!btn || btn.disabled) { return; }
      state.page = Number(btn.dataset.page);
      renderTable();
      renderPager();
      $("recordBody").scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  }

  // -------------------------------------------------------------------------
  // 弹窗：修改 / 删除
  // -------------------------------------------------------------------------

  function openModal(maskId) {
    $(maskId).hidden = false;
    document.body.classList.add("modal-open");
  }

  function closeModal(maskId) {
    $(maskId).hidden = true;
    document.body.classList.remove("modal-open");
  }

  function initModals() {
    document.querySelectorAll("[data-close]").forEach(function (btn) {
      btn.addEventListener("click", function () { closeModal(btn.dataset.close); });
    });
    document.querySelectorAll(".modal-mask").forEach(function (mask) {
      mask.addEventListener("mousedown", function (event) {
        if (event.target === mask) { closeModal(mask.id); }
      });
    });
    document.addEventListener("keydown", function (event) {
      if (event.key !== "Escape") { return; }
      if (!$("editMask").hidden) { closeModal("editMask"); }
      if (!$("confirmMask").hidden) { closeModal("confirmMask"); }
    });

    // 表格里的“编辑 / 删除”按钮
    $("recordBody").addEventListener("click", function (event) {
      var btn = event.target.closest("button[data-act]");
      if (!btn) { return; }
      var id = Number(btn.dataset.id);
      if (btn.dataset.act === "edit") {
        openEditModal(id);
      } else {
        openDeleteModal(id);
      }
    });

    App.initSegmented($("editTypeSeg"));

    $("editForm").addEventListener("submit", function (event) {
      event.preventDefault();
      var id = Number($("editId").value);
      var payload = {
        type: $("editType").value,
        date: $("editDate").value,
        category: $("editCategory").value,
        amount: $("editAmount").value,
        note: $("editNote").value
      };
      var btn = $("editSubmit");
      btn.disabled = true;
      api("/api/records/" + id, { method: "PUT", body: payload }).then(function (res) {
        toast(res.message || "修改成功");
        closeModal("editMask");
        return Promise.all([loadRecords(), loadOverview()]);
      }).catch(function (err) {
        toast(err.message, "error");
      }).then(function () {
        btn.disabled = false;
      });
    });

    $("confirmDelete").addEventListener("click", function () {
      var id = state.pendingDeleteId;
      if (!id) { return; }
      var btn = $("confirmDelete");
      btn.disabled = true;
      api("/api/records/" + id, { method: "DELETE" }).then(function (res) {
        toast(res.message || "已删除");
        closeModal("confirmMask");
        return Promise.all([loadRecords(), loadOverview()]);
      }).catch(function (err) {
        toast(err.message, "error");
      }).then(function () {
        btn.disabled = false;
        state.pendingDeleteId = null;
      });
    });
  }

  function openEditModal(id) {
    var record = findRecord(id);
    if (!record) { return; }
    $("editId").value = record.id;
    $("editTitle").textContent = "修改记录 · 序号 " + record.id;
    App.setSegmented($("editTypeSeg"), record.type);
    $("editDate").value = record.date;
    $("editCategory").value = record.category;
    $("editAmount").value = record.amount;
    $("editNote").value = record.note || "";
    openModal("editMask");
    $("editAmount").focus();
  }

  function openDeleteModal(id) {
    var record = findRecord(id);
    if (!record) { return; }
    state.pendingDeleteId = id;
    $("confirmText").textContent =
      "确定删除序号 " + record.id + " 的记录吗？\n" +
      record.date + " · " + record.category + " · " + record.type + " ¥" + money(record.amount) +
      (record.note ? "（" + record.note + "）" : "") + "\n删除后无法恢复。";
    openModal("confirmMask");
  }

  // -------------------------------------------------------------------------
  // 启动
  // -------------------------------------------------------------------------

  function init() {
    initAddForm();
    initFilters();
    initModals();
    loadMeta().then(function () {
      return Promise.all([loadOverview(), loadRecords()]);
    }).catch(function (err) {
      toast(err.message, "error");
    });
  }

  document.addEventListener("DOMContentLoaded", init);
})();
