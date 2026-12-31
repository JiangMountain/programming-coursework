/* ========== 攻略页 · 留言表单验证 ========== */

(function initGuideForm() {
  var form = document.getElementById("guideForm");
  if (!form) return;

  var nameInput = document.getElementById("name");
  var emailInput = document.getElementById("email");
  var citySelect = document.getElementById("city");
  var otherCityBox = document.getElementById("otherCityBox");
  var otherCityInput = document.getElementById("otherCity");
  var dateInput = document.getElementById("date");
  var peopleSelect = document.getElementById("people");
  var messageInput = document.getElementById("message");
  var msgCount = document.getElementById("msgCount");
  var formMsg = document.getElementById("formMsg");

  /* ---------- 小工具 ---------- */
  function setError(input, errId, text) {
    var errEl = document.getElementById(errId);
    if (errEl) errEl.textContent = text || "";
    if (input) input.classList.toggle("invalid", !!text);
  }

  function todayStr() {
    var now = new Date();
    var m = now.getMonth() + 1;
    var d = now.getDate();
    return now.getFullYear() + "-" + (m < 10 ? "0" + m : m) + "-" + (d < 10 ? "0" + d : d);
  }

  /* ---------- 出发城市选“其他”时出现输入框 ---------- */
  citySelect.addEventListener("change", function () {
    var isOther = citySelect.value === "other";
    otherCityBox.style.display = isOther ? "block" : "none";
    if (!isOther) {
      otherCityInput.value = "";
      setError(otherCityInput, "errOtherCity", "");
    }
  });

  /* ---------- 留言字数统计 ---------- */
  messageInput.addEventListener("input", function () {
    msgCount.textContent = messageInput.value.length + " / 200";
  });

  /* ---------- 各项校验 ---------- */
  function checkName() {
    var value = nameInput.value.trim();
    var msg = "";
    if (value === "") msg = "请填写称呼";
    else if (value.length < 2) msg = "称呼至少 2 个字";
    else if (value.length > 20) msg = "称呼不要超过 20 个字";
    setError(nameInput, "errName", msg);
    return msg === "";
  }

  function checkEmail() {
    var value = emailInput.value.trim();
    var msg = "";
    if (value === "") msg = "请填写邮箱";
    else if (!/^[\w.+-]+@[\w-]+(\.[\w-]+)+$/.test(value)) msg = "邮箱格式不对，比如 name@example.com";
    setError(emailInput, "errEmail", msg);
    return msg === "";
  }

  function checkOtherCity() {
    if (citySelect.value !== "other") {
      setError(otherCityInput, "errOtherCity", "");
      return true;
    }
    var msg = otherCityInput.value.trim() === "" ? "请填写出发城市" : "";
    setError(otherCityInput, "errOtherCity", msg);
    return msg === "";
  }

  function checkDate() {
    var value = dateInput.value;
    var msg = "";
    if (value === "") msg = "请选择出发日期";
    else if (value < todayStr()) msg = "出发日期不能早于今天";
    setError(dateInput, "errDate", msg);
    return msg === "";
  }

  function checkMessage() {
    var value = messageInput.value.trim();
    var msg = "";
    if (value === "") msg = "写两句吧，至少 10 个字";
    else if (value.length < 10) msg = "留言至少写 10 个字，方便我理解你的计划";
    setError(messageInput, "errMessage", msg);
    return msg === "";
  }

  // 失去焦点时顺手校验，不用等到点提交
  nameInput.addEventListener("blur", checkName);
  emailInput.addEventListener("blur", checkEmail);
  otherCityInput.addEventListener("blur", checkOtherCity);
  dateInput.addEventListener("blur", checkDate);
  messageInput.addEventListener("blur", checkMessage);

  /* ---------- 提交 ---------- */
  form.addEventListener("submit", function (e) {
    e.preventDefault();

    var results = [
      checkName(),
      checkEmail(),
      checkOtherCity(),
      checkDate(),
      checkMessage()
    ];
    var failed = results.filter(function (ok) {
      return !ok;
    }).length;

    if (failed > 0) {
      formMsg.className = "form-msg bad show";
      formMsg.textContent = "还有 " + failed + " 项需要修改，已经在对应位置标出来了。";
      var firstInvalid = form.querySelector(".invalid");
      if (firstInvalid) firstInvalid.focus();
      return;
    }

    // 收集勾选的兴趣
    var interests = [];
    form.querySelectorAll('input[name="interest"]:checked').forEach(function (box) {
      interests.push(box.value);
    });

    var cityText = citySelect.value === "other" ? otherCityInput.value.trim() : citySelect.value;

    var lines = [
      "计划已经整理好了，可以截图保存：",
      "称呼：" + nameInput.value.trim(),
      "邮箱：" + emailInput.value.trim(),
      "出发城市：" + cityText,
      "出发日期：" + dateInput.value,
      "出行人数：" + peopleSelect.value,
      "感兴趣：" + (interests.length ? interests.join("、") : "还没选"),
      "留言：" + messageInput.value.trim(),
      "（这张表只在本地校验，刷新页面后内容会清空）"
    ];

    formMsg.className = "form-msg ok show";
    formMsg.textContent = lines.join("\n");
    showToast("提交成功，计划已整理在下方");
  });

  /* ---------- 重置前确认 ---------- */
  form.addEventListener("reset", function (e) {
    if (!confirm("确定清空已经填好的内容吗？")) {
      e.preventDefault();
      return;
    }
    setTimeout(function () {
      formMsg.className = "form-msg";
      formMsg.textContent = "";
      msgCount.textContent = "0 / 200";
      otherCityBox.style.display = "none";
      form.querySelectorAll(".invalid").forEach(function (el) {
        el.classList.remove("invalid");
      });
      form.querySelectorAll(".err").forEach(function (el) {
        el.textContent = "";
      });
    }, 0);
  });
})();
