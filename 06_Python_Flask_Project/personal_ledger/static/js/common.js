/* common.js —— 两个页面共用的工具：金额格式化、转义、接口请求、轻提示、分段选择器 */
(function () {
  "use strict";

  var App = {
    /** 把数字格式化成两位小数的千分位字符串，如 1922.5 -> "1,922.50" */
    money: function (value) {
      var n = Number(value || 0);
      return n.toLocaleString("zh-CN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    },

    /** HTML 转义，用户输入的备注等文本插入页面前必须经过这里，防止脚本注入 */
    esc: function (text) {
      return String(text === null || text === undefined ? "" : text).replace(/[&<>"']/g, function (ch) {
        return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
      });
    },

    /**
     * 统一请求封装：自动处理 JSON、解析 {ok, message, data}，
     * 失败时抛出带中文 message 的 Error，页面只需 try/catch 并弹提示。
     */
    api: function (url, options) {
      var opts = Object.assign({ headers: {} }, options || {});
      if (opts.body && typeof opts.body !== "string") {
        opts.headers["Content-Type"] = "application/json";
        opts.body = JSON.stringify(opts.body);
      }
      return fetch(url, opts).catch(function () {
        throw new Error("无法连接服务，请确认 main.py 仍在运行");
      }).then(function (res) {
        return res.json().catch(function () {
          throw new Error("服务器返回的数据格式异常");
        }).then(function (data) {
          if (!res.ok || !data.ok) {
            throw new Error(data.message || "操作失败，请稍后重试");
          }
          return data;
        });
      });
    },

    /** 右上角轻提示，type: "success"（默认）或 "error" */
    toast: function (message, type) {
      var box = document.getElementById("toastBox");
      if (!box) { return; }
      var el = document.createElement("div");
      el.className = "toast " + (type === "error" ? "toast-error" : "toast-success");
      el.textContent = message;
      box.appendChild(el);
      // 下一帧再加 show，保证过渡动画生效
      requestAnimationFrame(function () { el.classList.add("show"); });
      setTimeout(function () {
        el.classList.remove("show");
        setTimeout(function () { el.remove(); }, 300);
      }, 2800);
    },

    /** 初始化分段选择器（支出/收入切换），点击后同步隐藏域的 value */
    initSegmented: function (container) {
      var hidden = container.querySelector('input[type="hidden"]');
      container.addEventListener("click", function (event) {
        var btn = event.target.closest(".seg-btn");
        if (!btn) { return; }
        container.querySelectorAll(".seg-btn").forEach(function (b) {
          b.classList.toggle("is-active", b === btn);
        });
        hidden.value = btn.dataset.value;
        container.dataset.value = hidden.value;
      });
      container.dataset.value = hidden.value;
    },

    /** 程序化设置分段选择器的选中项 */
    setSegmented: function (container, value) {
      var hidden = container.querySelector('input[type="hidden"]');
      container.querySelectorAll(".seg-btn").forEach(function (b) {
        b.classList.toggle("is-active", b.dataset.value === value);
      });
      hidden.value = value;
      container.dataset.value = value;
    }
  };

  window.App = App;
})();
